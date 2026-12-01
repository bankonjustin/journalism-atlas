# Atlas Design Rules for Claude Code — v16.3

*Owned by James Bareham. Implements DESIGN-TOKENS-v16.3.md. Where this file and CLAUDE.md differ on design, this file wins.*

## Locked rules (read first; DESIGN-TOKENS-v16.3.md § Governance, Locks and Exceptions)

- **Design values are locked to v16.** Every color, typeface, size, weight, spacing value, radius and component state comes from a role in v16. Never pick one. If something seems to need a value v16 doesn't have, don't build it: list it for James's next token version.
- **Apply briefs by role, not by resemblance.** If a brief, mockup or request names a font, color or rule not in v16 (for example Playfair Display, DM Sans, Space Mono, an orange "live" accent), don't map it to the nearest token. Apply the token for each element's role (a headline is Inter at its Type Scale size), build that, and list what the brief wanted that v16 can't give.
- **This holds whoever asks,** Justin and James included. Rules change only through a new token version.
- **Never edit to make a request fit:** `docs/design/*`, `assets/css/variables.css`, `scripts/check_brand.py`, `.github/workflows/brand-check.yml` or `.github/CODEOWNERS`. Changes to them come through a new token version. (James's GitHub review is deferred until the site is level-set; until then the build check is the lock.)
- **Undefined means unbuilt:** no dark mode, "live" color, warning color or page-local token sets until v16 (or a later version) defines them.
- **Run `python3 scripts/check_brand.py`** before asking for review. The build runs it too and fails on any new violation.
- **Exceptions (v16.3 § Exceptions): public means every rule.** Every page anyone can reach follows every rule, previews and unlisted pages included. An exception survives only for a co-branded project named by path (today: Nodes and Networks: `nn/`, `preview/nodes-and-networks-*`, `preview/nn-launch-kit/`, `assets/nn5/`, `nodes-networks-v5/`, `tools/preview-build/`) or for a page password-protected when v16.3 deploys. `atlas-portal/google-form-template.html` (Roboto) is exempt only on that condition; `check_brand.py` still exempts it until that is settled.

## Typography rules

- **Three typefaces only (v16.3 § Font Allowlist):** Inter 400/600/700 roman and italic (Inter 500 roman stays loaded only so older text doesn't shift), Merriweather 400 with italic 400 and 700 (editorial article prose only), Source Code Pro 500 (upright only), plus Material Symbols Outlined for icons. No other family anywhere, including system stacks typed on a page.
- **Typeface by role (v16):** every heading at every level is Inter (`--font-heading`), on every page. Merriweather (`--font-prose`) is running body prose inside editorial articles only (`watershed/`, long-form report pages). Never on landing, product, Pulse, For Brands, partner or City Lab pages, and never on a heading, claim, lede, numeral or pull quote.
- **Mono by role (v16):** Source Code Pro is for all-caps labels (Label 13px, 0.08–0.12em) and tags (Tag 12px, 0.08em) only. Sentence-case text is Inter Small 13px; bold numerals are Inter 700 at a type-scale size.
- **Type floor (v16):** no text below 12px anywhere, including charts, legends, tooltips, inline styles and canvas. 12px is Source Code Pro Tag only; all other text is 13px or larger. If text doesn't fit, change the layout, not the size.
- **Fonts are set only through `var(--font-primary|heading|mono|prose)`.** Only `variables.css` names a family. Pages don't load fonts; `header.js` does.
- **Text colors are role variables,** never `rgba()` white or black.
- **Font weights:** Inter 400/600/700, roman and italic; Source Code Pro 500, upright only. Inter 500 is not used in new code; existing uses sit in the brand-check baseline until the level-set, and `header.js` keeps loading it only so that text doesn't shift. No Inter italic 500, no 800 or 900.
- **Italics (v16.2):** never synthesized (`font-synthesis: weight`). Labels, tags, eyebrows and other Source Code Pro text are always upright. A title inside italic text is upright. When to italicize is a copy decision: see `ATLAS-EDITORIAL-STYLE-v1.md`.
- **Copy in editorial output** (essays, long-form reports, Field Studies, Field Reports, Lab Notes) follows `ATLAS-EDITORIAL-STYLE-v1.md`.

## v16.1 rules (carried into DESIGN-TOKENS-v16.3.md)

- **No provisional rules.** This file restates the tokens. A rule not in DESIGN-TOKENS-v16.3.md doesn't apply, wherever it's written.
- **Error red is `#b3261e` (`--color-error`).** Light surfaces: text, icons, outlines or fills. Dark surfaces: a fill with `--color-on-error` (`#ffffff`) text only, never text, icons or thin lines. Error text starts with "Error:" or sits beside an error icon.
- **No dark mode.** No `prefers-color-scheme` styles, no `color-scheme: dark`, no `data-theme` switching, on any page. A full site dark mode is a later initiative.
- **Acid and Lime tints** (with transparency) are allowed in `background`, `border-color`, `box-shadow`, `outline` and non-text graphic fills, until v17. Never as text, icons or thin strokes.
- **Interim treatments** (live signal, warnings, strokes on dark mastheads, tab strips, the Pulse share card): DESIGN-TOKENS-v16.3.md § Interim Treatments. There is no phone Display size: headings and every other type level are full size at every width.

## v16.3 rules (DESIGN-TOKENS-v16.3.md; restated, nothing added)

- **One container (§ Layout Container).** Every section's content sits in one container: 1440px maximum, 48px side padding at 768px and wider, 16px below. Backgrounds (bands, header, footer) run edge to edge. No section sets its own max-width or side padding. Card grids span the container (the 1200px grid is retired). The 680px text column caps running text and starts at the container's left edge. 768px is the only layout breakpoint.
- **One header and one footer (§ Site Header, § Site Footer).** Every public page loads the shared `header.js` and `footer.js` and never restyles them. The header is white on every page; the black header and `data-header-theme` are retired. The phone menu lists exactly the desktop nav items.
- **The exceptions rule (§ Exceptions).** See the Locked rules above: co-branded project by path, or password-protected at deploy; everything else, previews included, follows every rule.
- **The infographic register (§ Infographic Exception).** Only a graphic registered by name and path (today: the Pulse beat field and the home hero beat map) may break component states, stroke weights, shape sizes and opacities, and tints on graphic shapes. It never breaks the typefaces, the type floor, text contrast, keyboard access, the meaning of Acid Green or the meaning of Tier 4 colors. The page around it follows every rule.
- **Cards on dark sections (§ Cards).** Step 7 (`--color-surface-dark`) fill, 1px step-5 (`--color-border-on-dark`) outline, 6px radius. No white cards on dark sections.
- **No H4 style (§ Type Scale).** A heading below H3 uses the H3 style when it is a title and the Label style when it is a sub-section label.
- **Standalone links (§ Links).** A link on its own, outside a sentence, is an instruction link (Source Code Pro caps ending in →) or a button, never a sentence-case link.
- **Beat tags show no dot (§ Tags and Labels)** until the category-color project ships.

## What changes only with a new token version (James)

- Any color, typeface, size, weight, spacing value, radius, icon or component state not in DESIGN-TOKENS-v16.3.md
- Any new component type not already defined in the tokens doc
- Full card vs. small card definitions in the postcard system
- Any new exception to the font or color rules
- Any edit to the protected files listed under Locked rules

Everything else (product, structure, pages, copy, build, priorities) is Justin's call.
