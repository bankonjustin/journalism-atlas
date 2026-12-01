# Atlas v16.3 Layout, Header and Footer, Pulse and Home Page — Developer Brief (November 2026)

*For Justin, working with Claude Code. Implements DESIGN-TOKENS-v16.3. Written by Claude for James Bareham, November 30, 2026.*

This brief adds no design values. Every value comes from DESIGN-TOKENS-v16.3.md. Run it only after the v16.3 package gets a go. Source for the Pulse and home page findings: Atlas-Pulse-Review-2026-11-30.md (audited from saved copies of the live pages on November 30, 2026; selectors below are as found there).

## The Problem

- **Three width systems.** The header sits 32px from the window edge (`.top-nav` padding 2rem around a 1440px `.nav-container`), the footer 40px (`.site-footer` padding 40px), Pulse sections 152px at a 1440px window (`.sec-inner` / `.hero-inner`: 1200px with 32px padding), and home sections between 28px and 72px. On a phone: 16px, 20px, 32px and 40px. Nothing lines up.
- **The header and footer can vary by page.** `header.js` supports a black theme through `data-header-theme`; the phone menu lists three items the desktop nav doesn't; `footer.js` loads Source Code Pro 400 and sets footer text at 9–10px; the footer logo and copyright line don't match the spec.
- **Pulse v2** shipped pill-shaped lens tabs, Acid Green as a resting stroke, sizes between scale steps, Source Code Pro 400, and an invisible button (black text on `#121212`) caused by a second dark-surface class, `.on-dark-soft`.
- **The home page** loads JetBrains Mono (31 rules) and sets text as small as 8px. It uses 14 off-system grays, 17 transparent text colors, 100px pill radii, Tier 3 colors as tag text, Acid Green as a headline word, Dark Olive numerals at rest and a 56px headline.
- **`variables.css` has drifted** from the tokens: `--space-3xl` is 64px (tokens: 96px), `--touch-target-min` is 48px (44px), the focus-ring variables are swapped, and a 768px media query shrinks the headings.
- **`check_brand.py` let this through:** `pill-radius` only catches 999px and 9999px; `font-weight` only catches 800 and 900; Acid is only checked as a text color.

**What changes visibly:** every page's content lines up at 48px from the window edge on desktop (16px on phones), with backgrounds still edge to edge. The header is white everywhere. The footer text is larger and legible. Pulse and the home page lose their pills, colored tags and off-scale type; headings on phones are full size. The Pulse beat field fills `#121212` on hover. The site's colors, typefaces and layouts otherwise stay as they are.

## Step 1: Commit the Canonical Documents

1. Add `docs/design/DESIGN-TOKENS-v16.3.md` and `docs/design/ATLAS-BRAND-GUIDE-v5.3.md`, copied without edits from the approved package. `ATLAS-EDITORIAL-STYLE-v1.md` is unchanged.
2. `git mv` `DESIGN-TOKENS-v16.2.md` and `ATLAS-BRAND-GUIDE-v5.2.md` into `docs/design/archive/`.
3. Point current references at the new files:
   ```
   grep -rn "v16\.2\|v5\.2" --include="*.md" --include="*.js" --include="*.py" --include="*.html" --include="*.css" . | grep -v "docs/design/archive/"
   ```
   Change references that mean "the current canonical file" (`CLAUDE.md`, `WORKFLOW.md`, `docs/design/CLAUDE-DESIGN-RULES.md`, `README.md`, comments in `variables.css`, `header.js`, `check_brand.py`). Leave historical mentions ("v16.2: Inter Italic") as they are.
4. Update `docs/design/CLAUDE-DESIGN-RULES.md` to restate v16.3's new rules: the container, one header and footer, the exceptions rule, the infographic register, cards on dark, no H4 style, standalone links, beat tags without dots. It restates; it adds nothing.
5. Add `docs/briefs/Atlas-v16.3-Brief-2026-11.md` (this file).

## Step 2: `assets/css/variables.css`

```css
/* v16.3 layout container */
--container-max: 1440px;
--container-pad: var(--space-2xl);      /* 48px at 768px and wider */
--measure-text:  680px;                 /* the text column */

/* corrections (var-drift) */
--space-3xl: 96px;                      /* was 64px */
--touch-target-min: 44px;               /* was 48px */
--focus-ring-light: 2px solid #5d7400;  /* was Lime; literal, to match the tokens (var-drift) */
--focus-ring-dark:  2px solid #97d600;  /* was Acid */
--color-display-dark: #ffbc00;          /* comment: dark-surface display accent, not a dark-mode color */
```

```css
@media (max-width: 767px) {
  :root { --container-pad: var(--space-md); }   /* 16px below 768px */
}
```

**Delete** the `@media (max-width: 768px)` block that sets `--text-display: 40px`, `--text-h1: 30px`, `--text-h2: 24px` and `--text-h3: 18px`. No `--text-*` variable changes by width.

Search for `--space-3xl` uses; the change from 64px to 96px moves them. Review those pages on the preview.

## Step 3: The Shared Container (`assets/css/components.css`)

```css
.container {
  box-sizing: border-box;
  width: 100%;
  max-width: var(--container-max);
  margin-inline: auto;
  padding-inline: var(--container-pad);
}
.measure { max-width: var(--measure-text); }   /* running text: intros, notes, captions */
```

**Apply it everywhere content sits in a section.** The pattern: the section element keeps its background and vertical padding and has **no** horizontal padding or max-width; its direct inner wrapper gets `class="container"`.

| Where | Today | Change |
|---|---|---|
| Header (`header.js`, `header.css`) | `.top-nav { padding: 1rem 2rem }` around `.nav-container { max-width: 1440px }` | `.top-nav` padding-inline 0 (keep vertical padding, including `.scrolled`); add `container` to `.nav-container`; delete its own `max-width` |
| Strip (`header.css`) | `.atlas-strip__in { max-width: 1440px; padding: 0 8px 0 2rem }`, `16px` on phones | Add `container`; delete its own max-width and padding. The dismiss button sits inside the container's right edge |
| Footer (`footer.js`, `header.css`) | `.site-footer { padding: 56px 40px 32px }`, `.footer-inner { max-width: 1440px }`; `40px 20px 24px` on phones | `.site-footer` padding `56px 0 32px` (phones `40px 0 24px`); add `container` to `.footer-inner`; delete its own max-width |
| Pulse | `.sec-inner`, `.hero-inner` (`max-width: 1200px; padding: 0 32px`) | Replace both with `container`; delete the two rules |
| Home | Sections set their own padding: `.hero` (72px left), `.featured-section`, `.pulse-section`, `.research-section`, `.intel-thesis-band`, `.intel-section`, `.partner-section-v3`, `.db-section` (40px), `.stat-strip` (28px), `.credentials-strip` (centered), and `padding: 64px 0 64px 40px` on the hero inner grid | Each section's inner wrapper gets `container`; delete every horizontal padding and max-width on these sections and their wrappers (keep grid columns and vertical padding). The hero's two-column grid sits inside the container |
| Every other page | Search: `grep -rn "max-width: *1[0-9]\{3\}px\|padding-inline\|padding: [^;]*[0-9]px [0-9]" --include="*.css" --include="*.html"` | Same pattern. Inner layouts (grids, columns) stay inside the container |

**Running text:** add `measure` (or `max-width: var(--measure-text)`) to section intros and notes: Pulse `.sec-intro`, `.note-small`, `.field-caption`, `.field-count` (currently 680–760px), and home `.featured-sub`, `.pulse-sub`, `.hero-subhead`. Card grids span the container; delete any `max-width: 1200px` on grids.

**Full-bleed backgrounds stay** on the section elements. Nothing else changes.

## Step 4: The Shared Header (`assets/js/header.js`, `assets/css/header.css`)

1. **Retire the black theme.** Delete `HEADER_THEMES.black`, the `data-header-theme` lookup and the attribute it writes; the header is always white with `Atlas_logo_lockup_horizontal_blk_web.svg`. Delete the `:root[data-header-theme="black"]` blocks in `header.css` and `components.css`. Remove `data-header-theme` from any page's `<html>` tag (`grep -rln 'data-header-theme' .`).
2. **Phone menu = desktop nav.** In the mobile menu markup, keep exactly the five desktop items in desktop order: Pulse, For Brands, Research & Writing, How it works, About. Delete the Submit, Partners and Contact entries (Submit and Contact are already in the footer; Partners moves there in Step 5).
3. **Menu heading:** `.mobile-menu-header strong { color: var(--color-heading); }` (today it inherits a pale gray).
4. **Menu items:** `.mobile-menu-link { font-weight: 600; color: var(--color-heading); }` (was Inter 500).
5. **Header colors to roles:** `--header-border` and `--header-border-scrolled` → `var(--color-border)`; `--header-menu-border` → `var(--color-border)`; `--header-menu-hover-bg` → `var(--color-bg)`. Delete `--header-badge-fg` and `--header-badge-border` (transparent `color-mix` text) and any badge markup that uses them.
6. Nothing else in the header changes. `.top-nav.scrolled` keeps its shadow.

## Step 5: The Shared Footer (`assets/js/footer.js`, `assets/css/header.css`)

1. **Stop loading Source Code Pro 400:** delete the block in `footer.js` that adds `Source+Code+Pro:wght@400`.
2. **Logo:** `src="/assets/images/logos/Atlas_logo_lockup_stacked_wht_web.svg"`, `alt="The Independent Journalism Atlas"`.
3. **Partners link:** add `<li><a href="/partners">Partners</a></li>` to the About column, after Advisory Boards.
4. **Copyright line:** `© 2026 TIJA LLC`.
5. **Footer line text stays** "Independent journalism is moving. We're following it."
6. **Type** (replace lines ~382–392):

```css
.footer-col-title { font-family: var(--font-mono); font-size: var(--text-label); font-weight: 500; letter-spacing: .12em; line-height: 1.4; text-transform: uppercase; color: var(--color-text-on-dark-2); }
.footer-tagline   { font-family: var(--font-primary); font-size: var(--text-small); font-weight: 400; letter-spacing: normal; line-height: 1.5; color: var(--color-text-on-dark-2); }
.footer-copy      { font-family: var(--font-mono); font-size: var(--text-tag); font-weight: 500; letter-spacing: .08em; text-transform: uppercase; color: var(--color-text-on-dark-2); }
.footer-legal a   { font-family: var(--font-mono); font-size: var(--text-tag); font-weight: 500; letter-spacing: .08em; text-transform: uppercase; color: var(--color-link-on-dark); }
.footer-col a:hover, .footer-legal a:hover { color: var(--color-accent); text-decoration: underline; }
@media (hover: none) { .footer-col a, .footer-legal a { display: inline-block; min-height: 44px; } }
```

7. `.footer-bottom { border-top: 1px solid #1f1f1f }` is an off-system gray: use the footer-divider treatment from footer-redesign-spec.md (low-opacity white), which the tokens allow for dividers.

## Step 6: Exceptions

1. **Nodes and Networks** (`nn/`, `preview/nodes-and-networks-*`, `preview/nn-launch-kit/`, `assets/nn5/`, `nodes-networks-v5/`, `tools/preview-build/`): unchanged. It keeps its own header, footer, typefaces and palette, and stays exempt in `check_brand.py`.
2. **Google Form mock-up** (`atlas-portal/google-form-template.html`): before this deploy, either put it behind a password (for example, a Cloudflare Access rule on `/atlas-portal/`) or bring it into line (Inter instead of Roboto, the shared header and footer). If it isn't password-protected at deploy, remove its exemption from `check_brand.py`.
3. **Every other page,** previews included, follows every rule: remove any other path-based exemption from `check_brand.py`.

## Step 7: Pulse

Find the page by searching for `function renderPanel(`. All changes are in its `<style>` block and script unless noted.

**7.1 One dark-surface class.** `<section class="v2-sec on-dark-soft" id="beat-sample">` → `<section class="v2-sec" data-surface="dark" id="beat-sample">`; `#picks` → `data-surface="dark"` too. Rename every `.on-dark-soft` and `.on-dark` selector in the page CSS to `[data-surface="dark"]` and delete duplicates. This fixes the invisible "Brief your team" control and the focus ring color in that section. (`components.css` already keys on `[data-surface="dark"]`.)

**7.2 Lens tabs → secondary buttons.**
```js
`<button type="button" class="btn btn--secondary lens-tab" data-lens="${k}" aria-pressed="${k === lensTab}">${t}</button>`
```
```css
.lens-tabs { display: flex; flex-wrap: wrap; gap: var(--space-sm); margin: var(--space-md) 0; }
/* delete .lens-tab and .lens-tab[aria-pressed="true"] */
```

**7.3 Panel close button.** `class="btn btn--secondary fp-close"`; keep `.fp-close { display: none }` and show it below 900px as today; delete its own font, border, padding and radius. Bottom sheet corners: `.field-panel { border-radius: 6px 6px 0 0 }` (was 12px).

**7.4 Evidence line** (the card's lede):
```css
.story-evidence { font-size: var(--text-body); line-height: 1.6; color: var(--color-text); }
/* removed: border-left: 3px solid var(--color-accent); padding-left: 12px */
```

**7.5 Sizes to the scale.**

| Selector | Now | Change to |
|---|---|---|
| `.masthead-title` | `48px` literal | `var(--text-display)` |
| `.pulse-section-title` | `28px` literal | `var(--text-h2)` |
| `.field-panel h3`, `.story-lead h4`, `.pick-t`, `.chip-name`, `.side-t`, `.demo-card h3` | 18–20px, 600–700 | `var(--text-h3)`, weight 600, line height 1.3 |
| `.feed-text`, `.story-rel li`, `.rel-list li`, `.pick-why`, `.field-panel`, `.fp-top`, `.fp-beat`, `.fp-hint` | 15px | `var(--text-body)` |
| `.field-caption`, `.field-count`, `.fp-list li`, `.chip-why`, `.demo-card .why` | 14px | `var(--text-small)` |
| `.rel-by`, `.story-mix`, `.note-small`, `.fp-by`, `.fp-why`, `#field-table`, `.field-tip` | 13px literal | `var(--text-small)` |
| `.sec-intro` | 16px / 1.5 | `var(--text-body)`, line height 1.6 |

**7.6 Source Code Pro: Label vs Tag, always 500.**
```css
.eyebrow  { font-size: var(--text-label); letter-spacing: .12em; }   /* "Lead piece", "Also covered by", "Breaking out" */
.fp-sub   { font-size: var(--text-label); letter-spacing: .12em; line-height: 1.4; }  /* "One piece to read" */
.feed-src, .sq-eyebrow, .sq-by, .sq-foot { font-weight: 500; }
```

**7.7 Cards on the dark demo band.** `.demo-card` → `background: var(--color-surface-dark); border: 1px solid var(--color-border-on-dark); color: var(--color-text-on-dark-2)`; `.demo-card h3` → `#ffffff`; `.demo-card .why`, `.demo-card .note-small`, `.rel-by`, `.fp-why` inside it → `var(--color-text-on-dark-2)`; `.demo-card a` → `var(--color-link-on-dark)`, underlined, hover `var(--color-accent)`; `.lens-name` inside it → `#ffffff`.

**7.8 "Brief your team on…" as an instruction link,** in both the panel and the demo:
```js
`<a class="link-instruction fp-brief" href="/for-brands?issue=${encodeURIComponent(b.label)}">Brief your team on ${esc(b.label)} →</a>`
```
In the demo, replace `<a class="btn btn--secondary" …>Brief your team on Politics</a>` with `<a class="link-instruction" href="/for-brands?issue=Politics">Brief your team on Politics →</a>`. Delete `.fp-brief`'s own font and color rules.

**7.9 Beat field** (registered infographic; DESIGN-TOKENS-v16.3, Infographic Exception):
```css
.f-cluster.is-on .f-hull { fill: var(--color-surface-dark); stroke: var(--color-surface-dark); stroke-width: 1.5; }
.f-cluster.is-on .f-dot  { fill: var(--color-acid); fill-opacity: 1; }
.f-cluster.is-on .f-label { fill: #ffffff; stroke: var(--color-surface-dark); }
.f-cluster:focus-visible .f-hull { stroke: var(--color-focus-on-light); stroke-width: 3; }
/* .f-cluster.is-pinned keeps the same look as .is-on: delete the separate is-pinned stroke-width rule */
```
Keep `syncFieldState()` as it is: it already lights both the pinned cluster and the hovered one, and the panel follows the pinned cluster. Check that the focus ring still draws outside the hull when the cluster is lit (draw order: hull fill first, focus stroke last).

**7.10 Share card.**
- Weight: covered in 7.6.
- **No clipping:** after rendering, if `.sq` `scrollHeight` > 1080, hide `.sq-ev` for that card. Don't shrink type.
- **Credit line:** `.sq-foot` right side → "The Independent Journalism Atlas".
- **Preview:** show `.card-frame` only when its computed `--s` ≥ 0.5 (frame at least 540px wide). Below that, hide the frame and show the card's text (headline, quote, byline, evidence line) as ordinary page content in the section, using Body and Small.

**7.11 Copy.**
- Meta lines: build `creator · date · format · platform` with middle dots. The data has "Newsletter - Substack"; split on " - " and join with " · ".
- Panel dates: format `so.date` as "Nov 28" (not "2026-11-28").
- Share card quote: nested quotation marks become single quotes inside double ("…a 'dark money' pledge…").
- Ranges: wrap date ranges in `<span class="nowrap">` with `white-space: nowrap`.

**7.12 Delete unused CSS:** `.ai-tag`, `.proto-banner`, `.wk`, `.bar`, `.bar.now`, `.base`, `.axl`, `.axv`, and the comment "new patterns are listed in the notes under Questions for James."

## Step 8: Home Page

Find the page by searching for `class="hero on-dark"`. Mark the dark sections `data-surface="dark"` (`.hero`, `.featured-section`, the credentials strip, `.intel-thesis-band`) instead of `.on-dark`-only styling.

**8.1 Fonts.** Delete the page's Google Fonts link for JetBrains Mono (the first `css2` stylesheet link). Every `'JetBrains Mono', monospace` declaration (31) is replaced by role, per the table in 8.3. Delete `font-size: 11px !important` and every size below 12px.

**8.2 Colors to roles.**

| Off-system value | Where | Role |
|---|---|---|
| `#888`, `#999`, `#aaa`, `#666`, `#555`, `#bbb`, `#b0b0b8` as text on light | stat labels, cluster counts, research meta, partner links, db pub | `--color-text-secondary` (step 5) |
| `#d4d4d8`, `#e8e8eb` borders | cards, filters | `--color-border` (step 3) |
| `#1a1a1a`, `#1f1f1f`, `#0a0a0a`, `#050505`, `#1a1a2e` surfaces | hero viz panel, credentials strip, research card heads | `--color-surface-dark` (step 7) |
| `rgba(255,255,255,0.22–0.75)` text (17 rules) | hero note and viz labels, featured sub and editorial, credentials, outro first line, thesis coda | `--color-text-on-dark-2` (step 3), or `#ffffff` where it's a heading |
| Dark Olive numerals at rest (`.stat-num.green`, `.stat-plus`, `.cluster-count-n`) | stat strip, community cards | `--color-heading` (step 8) |
| Acid Green text at rest: `.hero-headline em` ("Moving."), `.featured-beat`, `.research-card-source-pill` fill, `.hero-stat-badge-num` | hero, featured, research | headline word → `#ffffff`; tags → see 8.4; stat → `#ffffff` |
| Dark Olive / Lime tint tags (`.research-badge`, the "Atlas Pulse · Updated…" chip) | research, Pulse digest | eyebrows (see 8.3) |

**8.3 Type to roles.**

| Element (selector) | Now | Becomes |
|---|---|---|
| `.hero-headline` | Inter 700, `clamp(34px, 4vw, 56px)` | Display: `var(--text-display)`, 700, lh 1.1 |
| Outro statement (the two `p` lines, "Independent journalism didn't collapse." / "It reorganized…") | Inter 700, `clamp(28px, 4vw, 56px)`; first line 35% white | Display; first line `--color-text-on-dark-2`, second `#ffffff` |
| `.hero-subhead` | 18px | Body |
| `.hero-small-note` | 12px, 25% white | Small, `--color-text-on-dark-2` |
| `.hero-eyebrow-pill` | JetBrains 9px in an Acid pill | Eyebrow: Label, `#ceff00`, no box |
| `.featured-eyebrow`, `.partner-label`, `.intel-thesis-coda`, `.pulse-beat-name`, `.research-badge`, "Atlas Pulse · Updated…" chip | JetBrains 9–11px, some in pills | Eyebrow: Label; step 5 on light, step 3 on dark; no box |
| `.featured-title`, `.pulse-headline`, `.research-headline`, `.intel-title`, `.db-section h2` | 20–28px, 700 | H2: `var(--text-h2)`, 700 |
| `.featured-name`, `.cluster-name`, `.db-card-name`, `.research-card-title-body`, `.research-card-title-text`, `.pulse-item-headline` | 13–18px, 400–700 | H3: `var(--text-h3)`, 600 (Pulse card pattern for `.pulse-item-headline`) |
| `.featured-sub`, `.pulse-sub` | 14px | Body, with `measure` |
| `.featured-editorial`, `.featured-pub`, `.research-card-desc`, `.pulse-free-notice`, `.cluster-creator-name`, `.cluster-count-lbl`, `.db-card-pub`, `.credentials-text`, `.credentials-orgs`, `.pulse-item-creator` | 12–14px; some JetBrains; some transparent | Small (Inter 13px); step 5 on light, step 3 on dark. Bold runs inside → 600 |
| `.stat-lbl`, `.pulse-item-meta`, `.research-card-status`, `.pulse-beat-count`, `.fp-label`, `.viz-label`, viz legend spans (`● Newsletter`), `.hero-stat-badge-lbl` | JetBrains 8–13px | Tag: Source Code Pro 500, 12px, caps, 0.08em; step 5 on light, step 3 on dark |
| `.stat-num`, `.hero-stat-badge-num`, `.cluster-count-n` | Inter 36px / JetBrains 22–28px | Inter 700 at H1 (36px) for stat tiles, H2 (28px) for cluster counts, H3 (20px) for the hero badge; `tabular-nums`; heading color for the surface |
| `.partner-logo-text` | Inter 15px 700, `#b0b0b8` | Body link (16px), `--color-link`, underlined |
| Close "×" in the hero viz (`span`, Arial 18px) | text character | Material Symbols `close`, 24px, `#ffffff`, in a 44px button |

**8.4 Tags and pills.**

| Element | Now | Becomes |
|---|---|---|
| `.hcn-pill` (hero beat filters: Politics, Tech…) | `<button>`, JetBrains 8px, Tier 3 colored text and outline, 100px radius | **Secondary buttons on dark** (`class="btn btn--secondary"`), `aria-pressed` for the selected beat; color stays in the graphic only |
| `.featured-beat` (Economics, History & Culture…) | Acid text, Acid tint fill, full-width pill | **Beat tag on dark:** Tag, `#ffffff` text, 1px `--color-border-on-dark`, 6px radius, as wide as its text, no dot |
| `.db-pill.platform` (NEWSLETTER, WEBSITE) | white on black pill | **Content-type tag:** `#000000` text on `--gray-neutral-3` fill |
| `.db-pill.topic` (TECHNOLOGY…) | gray outline pill | **Beat tag (light):** `#303030` text, 1px `--color-border`, no dot |
| `.research-card-source-pill` (ATLAS ESSAY, PROJECT C) | black on Acid pill | **Content-type tag** |
| Every `border-radius: 100px`, `8px`, `4px`, `3px`, `2px`, `1px`, `16px 16px 0 0` | — | `6px` (cards, tags, buttons, inputs), `6px 6px 0 0` (bottom sheet), `0` for chart bars, `50%` for avatars and dots only |

**8.5 Cards on dark** (`.featured-section` creator cards): `--color-surface-dark` fill, 1px `--color-border-on-dark` outline, 6px radius. Instruction links stay white with Acid hover.

**8.6 Home hero beat map** (registered infographic): its shapes, sizes and opacities may stay as they are, including brand secondary colors for beats (the known interim state). Its text follows 8.3 (no JetBrains, nothing under 12px, no transparent text), and its filters follow 8.4.

**8.7 Data bug.** Pulse digest items show "Nov 30 · undefined": when the publication is missing, render the date alone.

**8.8 Copy.**
- `.hero-subhead`: "The Atlas maps it—about {{CREATOR_COUNT}} verified creator-journalists, organized by beat, platform, and geography." (no spaces around the em dash; "about" before the count).
- `.hero-eyebrow-pill` → eyebrow text "About {{CREATOR_COUNT}} verified creator-journalists".
- Outro: "It reorganized—around beats and platforms, not mastheads." (no spaces around the em dash).
- Stat tiles show the count alone (no "about").

## Step 9: `scripts/check_brand.py`

Add the eight new v16.3 rules and the stricter radius rule (DESIGN-TOKENS-v16.3, Enforcement):

1. **`font-load`:** fail on any font `<link>`, `@import` or `@font-face` outside `assets/js/header.js`, except Merriweather on editorial article paths.
2. **`font-scale`:** fail on a `font-size` not in {48, 36, 28, 20, 16, 13, 12}px or their `var(--text-*)` (15px only in `.btn` rules), in CSS, inline styles, SVG `font-size` attributes and canvas fonts; fail on a media query that sets a `--text-*` variable. Accept the share card's 96/38/34/26/24px only in the `.sq*` rules on the Pulse page.
3. **`weight-by-family`:** fail on Source Code Pro (or `var(--font-mono)`) without weight 500, and on a mono rule that inherits a different weight; fail on new Inter 500.
4. **`radius`** (replaces `pill-radius`): allow only `0`, `6px`, `6px 6px 0 0` and `50%`.
5. **`acid-on-light`:** fail on `#ceff00` / `var(--color-acid)` / `var(--color-accent)` in `color`, `border*`, `outline` or `stroke` in rules not scoped to `[data-surface="dark"]` / `.on-dark` / `.f-cluster.is-on` (the beat field's lit cluster is a dark shape). Fills and tints pass.
6. **`surface-class`:** fail on any class matching `on-dark-*` other than `.on-dark`, and on a section with a `--color-surface-dark` or black background lacking `data-surface="dark"` or `.on-dark` (skip `.site-footer`).
7. **`container`:** fail on `max-width` above 680px or on horizontal padding in a rule targeting a `section` or its direct child, unless it's `.container`.
8. **`shared-chrome`:** fail on a public HTML page that doesn't include `header.js` and `footer.js`; fail on selectors starting `.top-nav`, `.mobile-menu`, `.atlas-strip` or `.site-footer` outside `assets/css/header.css`; fail on `data-header-theme`.
9. **`var-drift`:** parse `DESIGN-TOKENS-v16.3.md`'s CSS blocks and fail if `variables.css` defines a different value for the same variable. Compare **resolved** values (follow `var()` references to their hex or px), so `--color-accent: var(--color-acid)` matches `#ceff00`.
10. **Exempt paths:** the Nodes and Networks paths; the Google Form mock-up only if Step 6.2 password-protected it.
11. **Baseline:** new rules start with their own counts in `scripts/brand-baseline.json` for other pages. The files this brief touches (Pulse, the home page, `header.css`, `header.js`, `footer.js`, `variables.css`, `components.css`) must report **zero for the nine v16.3 rules** *[reworded Nov 30 2026; original: "zero for every rule"]*; their older v16.2 violations are cleared only where Steps 7 and 8 remove them.

## Acceptance Checks

1. `python scripts/check_brand.py` passes. *[Reworded Nov 30 2026, Justin's ruling 5; original: "The touched files report zero for every rule, and no other file's count goes up."]* The seven touched files report zero for the nine v16.3 rules, plus any older violation Steps 7 and 8 clear as a side effect; their remaining older violations stay in the baseline until the level-set. No other file's count goes up.
2. **Alignment:** at window widths of 1440px and 1920px, the header logo, the strip text, every section's first line of content and the footer logo start at the same x position (48px from the edge at 1440px; 288px at 1920px), and the right edges match. At 390px they all start at 16px. Check Pulse, the home page and three other pages by rendering with 1px guide lines at those positions.
3. **Backgrounds** of dark bands, the header and the footer still run edge to edge at every width.
4. **Header:** white on every page; no `data-header-theme` anywhere. The phone menu lists Pulse, For Brands, Research & Writing, How it works and About, in that order; "Menu" reads in black.
5. **Footer:** no text under 12px on any page; footer line in Inter 13px; copyright "© 2026 TIJA LLC"; Partners in the About column; the stacked web logo; no request to `Source+Code+Pro:wght@400`.
6. **Pulse:** lens tabs are 44px secondary buttons (rest black outline; hover Acid; selected black fill); the "Brief your team" links read as instruction links in both places and the demo section's focus ring is Lime; no green on story cards at rest except body links; demo cards are `#121212` with a `#5e5e5e` outline; no text at 14, 15 (outside buttons) or 18px; every Source Code Pro run is 500.
7. **Beat field:** hovering a cluster fills it `#121212` with Acid dots and white labels; clicking gives the same look and updates the panel; with one cluster clicked, hovering another lights both, and the panel stays on the clicked one; Tab reaches each cluster and shows the Dark Olive ring.
8. **Share card:** no clipped text at 1080×1080; credit line "The Independent Journalism Atlas"; at a 390px window the scaled preview is replaced by text.
9. **Home page:** no JetBrains Mono requested or used; no text under 12px; no pills; "Moving." is white; numerals are black on light and white on dark; hero beat filters are 44px secondary buttons; "undefined" never appears.
10. **Phones:** headings are full size (Display 48px) at 390px, with no horizontal scrolling.
11. **Dark mode stays out:** no `prefers-color-scheme`, `color-scheme` or theme toggle.
12. **Nodes and Networks** looks unchanged at /nodes-and-networks/ and on its preview paths.
13. James reviews the Cloudflare preview against checks 2–9.
