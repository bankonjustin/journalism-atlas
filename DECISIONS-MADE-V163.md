# DECISIONS-MADE-V163 (pass 1 of 4, Mon Nov 30 2026, evening)

Pass 1: docs, session rules, the nine new build rules in measuring mode. No page changed visually. Nothing committed or pushed.

## Step 0: facts and assumptions

| Item | Result | Note |
|---|---|---|
| Both repos clean at start | confirmed | `git status` empty in both at 22:07 ET. Not in the 3 to 5 AM window. |
| Package at `~/Downloads/Atlas-v16.3-Package` | confirmed | 5 files. |
| No root `DESIGN-TOKENS.md` | confirmed | |
| No `proposed/v16.2-package/` or `proposed/v16.3-package/` in either repo | confirmed | The package outline's instruction to delete them is moot. |
| `CLAUDE.md`'s five contradictions | **differs in detail** | Three were in `CLAUDE.md` (black header line 88, beat-tag dot line 84, Inter 500 "interim" line 115, plus the logo-table row for the black header). The exceptions list and the "phone Display size" interim were in `docs/design/CLAUDE-DESIGN-RULES.md` (lines 13 and 33), not `CLAUDE.md`. `CLAUDE.md` had neither, so I added both statements there. |
| `brand-baseline.json` shape | confirmed | `{"index.html": {"color": 118, "color-func": 42, "font-family": 47, "font-literal": 52, "font-size": 45}, ...}`: file, then rule, then count. |
| `check_brand.py` structure | confirmed | One procedural `scan(path, text)`; a rule exists when `add("<rule>", pos, detail)` is called with its name; no registry. Existing rule names are in the module docstring. |
| 61 files outside the seven carry new-rule violations | confirmed | With the real rules: 61 of 68 files with any new-rule baseline entry. |
| 36 public pages miss `header.js` and/or `footer.js` | confirmed | 11 miss both, 25 miss the footer only, none miss only the header. |
| `--touch-target-min` is not in the tokens' CSS blocks | confirmed | Added as a named extra check. |
| `header.css` line 1 imports JetBrains Mono, reaching 44 pages | confirmed | Only `partners/index.html` visibly depends on it (see the inventory). |
| `gen_public.py` line 7 `.group(0)` on the 768px block | confirmed | Fixed in Task 3. |
| `build-dist.sh` runs `check_brand.py` and a failure stops the deploy | confirmed | Line 11: `python3 scripts/check_brand.py \|\| { ... exit 1; }`. |
| `docs/design/archive/` exists | confirmed | |
| `ATLAS-EDITORIAL-STYLE-v1.md` present and unchanged | confirmed | Untouched. It still names v16.2 and v5.2 in six places (see "Left alone"). |
| Nothing but `gen_public.py` regenerates `pulse.html` | confirmed | `update_pulse.py`, `pulse_digest.py`, `pulse_review_apply.py` write the private v1 copy via `pulse_paths.py`, which refuses the live page. `gen.py` is the prototype generator and writes `../index.html`. |

JetBrains Mono per file (declarations): `index.html` 46 (own link at line 35), `partners/index.html` 1, `assets/css/header.css` 1 (`.nav-soon-badge`, unused) plus the import at line 1. Comments only in `header.js` and `footer.js`.

## What I did and the calls I made

1. **Filed the canonical docs.** `DESIGN-TOKENS-v16.3.md` and `ATLAS-BRAND-GUIDE-v5.3.md` copied byte-for-byte (verified with `cmp`) into `docs/design/`. v16.2 tokens and v5.2 guide moved with `git mv` into `docs/design/archive/`. The v16.3 brief and Pulse review copied into `docs/briefs/`.
2. **The two Chat briefs are filed condensed.** I had the pass-1 and preflight briefs as pasted chat text, not as files, so `docs/briefs/ATLAS-V163-PASS1-DOCS-GUARDRAILS-BRIEF-v1.0.md` and `ATLAS-V163-PREFLIGHT-BRIEF-v1.0.md` are faithful condensations (each says so in its last line). Replace them with the verbatim originals if you want exact copies.
3. **Reference sweep.** Repointed to v16.3 / v5.3 where the mention means "the current canonical file": `CLAUDE.md` (all pointers, header line, last-updated), `WORKFLOW.md` (5 lines), `README.md:111`, `START-HERE.md` (lines 5, 8, 29; line 29's "earlier versions" list now includes v16.2 and v5.2), `_reference/james-design-principles.md:3`, `build-dist.sh` (comment and failure message), `scripts/check_brand.py` (docstring, failure message, one comment), `docs/design/CLAUDE-DESIGN-RULES.md`, and comment-only changes in `for-brands.html` (2 lines) and `chicago-survey.html` (1 line). Historical mentions ("v16.2: Inter Italic", "v16.2: Source Code Pro is always upright") were left.
4. **Session rules.** The five fixes are in `CLAUDE.md` (see the report table). `CLAUDE-DESIGN-RULES.md` is now v16.3: exceptions line replaced, Inter 500 and phone-size wording corrected, and a new "v16.3 rules" section restates the container, one header and footer, the exceptions rule, the infographic register, cards on dark, no H4 style, standalone links and beat tags without dots. `WORKFLOW.md` and `README.md` held none of the five statements; they only needed the pointer updates.
5. **"Pulse is generated" note** added to `CLAUDE.md` under the non-negotiable rules. I also noted there that the Monday job still rewrites the `index.html` snapshot and `data-pulse-fallback` text.
6. **Generator.** `gen_public.py` line 7 now tolerates a missing 768px block (empty string plus a log line). Output unchanged: byte-identical to the live `pulse.html` before and after. Simulated pass 2: completes, reports the missing block, output also byte-identical (the page links `variables.css` instead of embedding the block, so it produces no `pulse.html` diff; the visible change comes only through the linked stylesheet).
7. **Rules.** Nine rules in `check_brand.py` (`scan_v163`), `pill-radius` retired into `radius`. Baseline rewritten with `--write-baseline`: older-rule counts unchanged (diffed), `pill-radius` 14 folded into `radius`. `check_brand.py`, `--tight` and `--guard-baseline HEAD` all pass. I ran `check_brand.py` exactly as `build-dist.sh` invokes it and did not run the whole script, because it deletes and rebuilds `dist/` and runs the N&N build, which is not needed to prove the check.
8. **Inventory** written to `docs/briefs/V163-WORKING-INVENTORY.md`.

### Approximations in the real rules (also commented in the code)
- `acid-on-light`: scoping by selector text only; a dark band styled through an unscoped selector is over-counted.
- `container`: "targets a section or its direct child" is matched by element selector `section`, classes used on a `<section>` or its first child in the same file, and (CSS files only) section-like class names. The count (114) is lower than the preflight's rough scan (242), which also matched by name in HTML.
- `surface-class`: the "dark section without `data-surface`" check only fires when the same file's CSS gives the section's class a black or surface-dark background. Today that finds only `pulse.html` (8). Dark bands styled elsewhere are invisible to it.
- `weight-by-family`: a mono rule with no `font-weight` is flagged as "inherits" even if its parent sets 500; every explicit Inter 500 counts.
- `font-scale`: `em` and `%` sizes are flagged. 15px passes only inside `.btn` rules; share-card sizes only in `.sq*` rules on `pulse.html`.
- `var-drift`: compares `variables.css` only, on resolved values, including different values inside `@media`. Pages that redefine tokens inline (`watershed/index.html` and `watershed/methods/index.html`: `--color-text #303036`, `--color-text-secondary #5e5e64`, `--color-text-on-dark-2` and `--color-border #c6c6cd`) are **not** covered; the brief's rule names `variables.css`.
- `font-load`: literal reading of the brief: any `@font-face` outside `header.js` fails, including the three local-only fallback faces in `variables.css` (see For Justin, 5).

### Exempt paths
Nodes and Networks paths exempt as listed in the tokens. **CONDITIONAL:** `atlas-portal/google-form-template.html` stays exempt in `check_brand.py` for now; v16.3 keeps that exemption only if the page is password-protected when v16.3 deploys.

### Left alone (on purpose)
- `ATLAS-EDITORIAL-STYLE-v1.md` still points at "DESIGN-TOKENS-v16.2.md" and "ATLAS-BRAND-GUIDE-v5.2.md" in six places. The brief says not to touch it; it now points at archived files. Either a one-line pointer fix or a v1.1 is needed.
- `variables.css:317`, `header.css:15` and `:18`, `research-hub.css:11` carry comments naming v16.2. The brief forbids editing those files in pass 1; they are comments only, for pass 2 or 3.
- `check_brand.py` has a comment on `SERIF_ARTICLE_PATHS` dated "Dec 1 2026", a future date relative to today (Nov 30). I did not touch it.
- Pages in the `shared-chrome` baseline were not touched.
- No secrets seen in any file I touched or filed.

### Corrections to earlier numbers
- `index.html` carries **304** older (v16.2) violations, not 262 (118 + 42 + 47 + 52 + 45). `header.css` is 18 as stated. This correction applies to the preflight report and the pass-1 brief.

## For Justin

**1. In pass 3, what does "zero for every rule" mean on the seven files?**
- *Recommendation:* the nine new rules, plus only those older violations the v16.3 steps already remove (the JetBrains and font-literal hits on `index.html`). Everything else stays baselined until the level-set.
- *Cost, nine rules only:* quickest. `index.html` still carries off-palette colors (118 hex, 42 `rgb()`) and `header.css` 18, so acceptance check 1 ("zero for every rule") needs rewording.
- *Cost, everything:* `index.html` needs 304 more fixes, mostly the home page's color cleanup. That is a large visible job and makes pass 3 several times bigger. It also fits the brief's wording literally.

**2. The Farhi draft (`preview/draft-wm-hiq9khln/index.html`), going to the Poynter editor this week.**
- *Recommendation:* exclude it from pass 2's timing: run Step 2 (the 768px block and `--space-3xl`) after the send.
- *Gate it:* an Access rule on `/preview/draft-wm-hiq9khln/*` satisfies the exceptions rule and holds it back from any deploy change, but the editor has to get through a login. Cost: Cloudflare dashboard work, and friction for the reader.
- *Let pass 2 change it:* only phone headings grow (40 to 48, 30 to 36, 24 to 28, 18 to 20px) and `main` gets 32px more bottom padding. Cost: the page changes between what you tested and what the editor opens, and on a phone it is the first thing they see.
- *Exclude until it ships:* as recommended, costs only a few days' delay on Step 2.

**3. `/atlas-portal/`: password-protect before deploy, or drop the Roboto exception.**
- *Recommendation:* drop the exception. The build stays green because the baseline absorbs the page's counts, and nothing depends on Cloudflare Access.
- *Cost, drop it:* the mock-up stops mirroring Google Forms' look, and its Roboto becomes a baselined violation to fix later. It is still publicly reachable.
- *Cost, protect it:* an Access rule on `/atlas-portal/`, which also covers the portal's own page. It must still be in place when v16.3 deploys, so the deploy now depends on a dashboard setting.

**4. Remove the `header.css` JetBrains import in pass 2 or pass 3?**
- *Recommendation:* pass 2, in the same change that edits `header.css`, together with converting `.partners-eyebrow` on `partners/index.html` (its only live dependent) to a Label.
- *Cost, pass 2:* touches one page outside the brief's list (`partners/index.html`), in one rule.
- *Cost, pass 3:* JetBrains keeps loading on all 44 pages in the meantime, so acceptance check 9 can't pass until then. No visible harm.

**5. (Raised during the work) `font-load` and the fallback faces.** `variables.css` has three local-only `@font-face` rules ("Inter Fallback", "Source Code Pro Fallback", "Merriweather Fallback"). The brief says `variables.css` must reach zero, and the rule says any `@font-face` outside `header.js` fails. *Recommendation:* allow `@font-face` rules with only `local()` sources in `variables.css` (one constant, `FONT_LOAD_ALLOW_LOCAL_FALLBACK`, in `check_brand.py`) and ask James to confirm. *Cost:* a one-line rule change now, or moving the faces into `header.js` in pass 3.

**6. (Raised during the work) Token prose versus CSS.** `--touch-target-min` (44px) exists only in the tokens' prose, and `watershed/` pages redefine four colors inline. Ask James to carry the first in a CSS block in v16.4, and to say whether watershed's inline tokens are allowed.

---

# FINISH RUN (ATLAS-V163-FINISH-BRIEF v1.0, Nov 30 2026, evening): Steps 2 to 9

Justin's rulings applied: Farhi draft fully on-system; Google Form mock-up loses its exemption; `header.css` JetBrains import and `partners/index.html` eyebrow gone; fallback `@font-face` carved out of `font-load`; "zero" = the nine v16.3 rules plus older violations Steps 7 and 8 cleared.

## Calls made by the lead session
1. **Step 0:** the two Chat briefs' originals are NOT in `~/Downloads/` (only `V163-PREFLIGHT-REPORT-2026-11-30.md` and the package), so the condensed retypings in `docs/briefs/` stay; the finish brief is filed condensed too. Pre-run snapshot is in `~/Downloads/v163-finish-before/`.
2. **Fallback faces:** `check_brand.py` carve-out is by family (Inter, Source Code Pro, Merriweather "Fallback"), local()-only, in `assets/css/variables.css` only. Marked PROVISIONAL, pending James. Constants `FALLBACK_FACE_FILE`, `FALLBACK_FACES`.
3. **`var-drift` and the tokens' own media override:** `--container-pad` is overridden in `@media (max-width: 767px)` in the tokens themselves; the rule now compares a media override against the tokens' own media value, not the base.
4. **`container` rule:** section classes now match as whole class names (a substring match flagged `.hero-label` because `hero` is a section class). Two forks hit this independently.
5. **Header container without `components.css`:** 12 pages load `header.css` without `components.css` (8 of them without `variables.css`). `header.css` therefore restates the container values (`.nav-container.container`, `.atlas-strip__in.container`, `.footer-inner.container`) with literal fallbacks, so the header and footer line up on every page. `components.css` carries the canonical `.container` and `.measure`.
6. **`header.css` sizes not in the brief:** nav links and the search box 15px to Body 16px; search button to `var(--text-button)` (15px, button role); mobile search 14px to Body; strip text 14px to Small 13px. Needed for zero `font-scale`. Nav-link width grows about 7%, so the hamburger switch at 1280px still leaves a positive gap (checked by arithmetic, not by render). Dead `.material-symbols-outlined` size rules removed.
7. **Footer logo stand-in:** `Atlas_logo_lockup_stacked_wht_web.svg` did not exist in the repo. I copied `Journalism_Atlas_wordmark_stacked_white.svg` to that name (same artwork the footer already showed; the header lockup precedent was also byte-identical). **James should supply the real file.**
8. **`.btn-icon:hover`:** border colour Acid to transparent (the Acid fill paints under the border, so no visible change); an Acid border on a light surface fails `acid-on-light`.
9. **Footer hover rules** scoped as `.site-footer.on-dark ...` so `acid-on-light` sees the dark surface.
10. **Watershed:** `watershed/index.html` was the only page with `data-header-theme="black"`. The attribute is removed, so its header is now white like every other page.
11. **Google Form mock-up:** rewritten on tokens (Inter, role colours, 6px radii, shared container, header, footer, primary buttons); the Roboto exemption is removed from `check_brand.py`. It reports zero on every rule. It is still publicly reachable.
12. **Exemptions in `check_brand.py` now:** Nodes and Networks paths only (plus non-published folders: `_deprecated/`, `_reference/`, `node_modules/`, `dist/`, `outputs/`, `qa/`, `docs/`, `sessions/`, `.claude/`, `.beads/`, `pipeline/`, `scripts/`, which were never public pages). Removed: `atlas-portal/google-form-template.html`. `SERIF_ARTICLE_PATHS` (watershed, creator-election) is a scope for Merriweather, not a rule exemption, and stays.
13. **Nodes and Networks:** its paths are untouched in the tree. The published report at `/nodes-and-networks/` loads the shared `header.css` and `header.js` (not `footer.js`) and uses none of the changed variables, so the v16.3 header alignment (content at the container edge, 48px padding) reaches its header and strip. Its content, fonts and palette do not change. Acceptance check 12 ("looks unchanged") is therefore true for the report body and not literally true for its header band.
14. **Preview:** no push was allowed, so there is no Cloudflare preview URL. `build-dist.sh` ran clean locally (`dist/`, ignored by git). Pushing the branch from GitHub Desktop creates the preview.
15. **Browser/launch.json:** the Pulse fork edited `/Users/bankids/Documents/GitHub/.claude/launch.json` temporarily and restored the original `collab-preview` entry; verified present.
16. **Acceptance check 1 reworded** in `docs/briefs/Atlas-v16.3-Brief-2026-11.md` (also Step 9 item 11); old and new text are quoted in place.

## Fork logs (verbatim)

### pulse
# Pulse fork decisions (section D + Pulse part of Step 3)

Files changed (private repo, `~/Developer/atlas/journalism-atlas-private/experiments/pulse-v2/work/`): `gen_public.py`, `public.css`, `hero.css` (NEW), `hero-mobile.css` (NEW), `pulse-v2-staged.html` (regenerated output). Public repo: `pulse.html` only, copied from `pulse-v2-staged.html` (the W48 shipping workflow). Archive file untouched.

## Judgment calls
1. **Slice made resilient by moving the CSS out of the archive, not by markers.** The hero/field/panel CSS (old `splitlines()[588:641]`) and the bottom-sheet CSS are now `work/hero.css` and `work/hero-mobile.css`, extracted byte for byte once (proved: output stayed byte-identical to the live page before any 7.x edit). Step 7 edits those files. The archive is still read, but only by content markers (`// ── Field ───`, `// ── What mattered`, `PULSE:HEAD` markers, the field-data and table tags) and a missing marker now stops the build with a clear message. No line-number slicing remains. Reason: markers would still have left the CSS living in a frozen v1 snapshot that nobody should edit.
2. **Container**: `.sec-inner`/`.hero-inner` replaced by `class="container"` in the generator markup; both rules deleted from `hero.css`. `measure` applied as `max-width: var(--measure-text)` on `.sec-intro`, `.note-small`, `.field-caption`, `.field-count`, `.feed-text` (note-small and field-caption were 760px, now 680px per the tokens).
3. **7.1**: `#beat-sample` and `#picks` carry `data-surface="dark"`. Selector is `section[data-surface="dark"]` (not `.v2-sec[...]`) because the real rule treats any class in a dark-background selector as a dark class and then flags every `.v2-sec` section.
4. **Share card keeps its design.** For `acid-on-light` the card element gets `data-surface="dark"` and its two Acid rules are scoped `.sq[data-surface="dark"] ...`. It is a black canvas, so this is accurate, and no value changed. Mono rules got `font-weight:500`.
5. **7.2 and components.js**: `components.js` mirrors a `.is-selected` class onto `aria-pressed` for any `.btn--secondary` group, which silently reset the lens tabs to all "false". The tabs now carry `.is-selected` as the source of truth (generator markup and click handler) alongside `aria-pressed`. Found by rendering, not by the check.
6. **7.9 focus ring**: the hull stroke is centered on the path, so "outside the hull" is done with `paint-order: stroke`, 6px wide (3px visible outside), fill `--color-bg` at rest and `#121212` when lit. Verified in the browser: ring Dark Olive, 6px, `paint-order: stroke`, lit fill `rgb(18,18,18)`, dots Acid, labels white.
7. **7.10**: frame shown only when `min(540, parent width)/1080 >= 0.5`; below that the frame is hidden and a `.card-text` block (headline, quote, byline, evidence, Body and Small) shows. `.sq-ev` is hidden when `.sq` `scrollHeight > 1080` (re-run after fonts load). At 1440 the card's content measures 1126px with the evidence line, so the evidence line is hidden on the current W48 card: this is the designed fallback, not a bug, but the card as shown now has no evidence line. Credit line right side is "The Independent Journalism Atlas".
8. **7.11**: platform split on " - " and joined with " · " (story meta and card byline); panel date via `fmtD` ("Nov 28"); nested quotes in the card quote become single curly quotes (the DNC quote renders "...a ‘dark money’ pledge..."); `nowrap` spans on date ranges in the evidence line, the card eyebrow-adjacent copy, the masthead dateline (regex on the masthead string only, never on the JSON).
9. **7.12**: deleted `.ai-tag` (and the dead `labels_reviewed == false` AI-tag branch in the generator), `.proto-banner`, `.wk`, `.bar`, `.bar.now`, `.base`, `.axl`, `.axv`, the "Questions for James" comment, and the dead `weekly_svg()` function that was the only user of the chart classes.
10. 7.5 also moved `.story-label`, `.chip-name`, `.side-t` and `.field-panel h3` to H3/600/1.3, and `.fp-beat`'s `font:` shorthand to `var(--text-body)`, for consistency with the table.

## Verification
- `pulse.html` reports zero for ALL rules (nine v16.3 and the older ones) in `check_brand.py --report`.
- Diff vs `~/Downloads/v163-finish-before/pulse.html`: 195 changed lines, all attributable (Step 3 18, 7.1 23, 7.2 8, 7.3 12, 7.4 14, 7.5/7.6 61, 7.7 2, 7.8 5, 7.9 11+3 comment lines, 7.10 15+1 comment, 7.11 17, 7.12 4+1). No unattributed hunks.
- Proofs: two generations cmp-identical; a fresh copy of `pulse-v2/` run W49-style reproduces the fixed `pulse.html` and differs from the pre-run page; `pulse_paths.guard()` refuses both `PULSE_HTML` and `ATLAS_PUBLIC_REPO` pointing at the live page (exit 1, `REFUSED`), the no-env default is `pipelines/pulse/v1-working/pulse-v1.html`, live file mtime unchanged.
- Rendered at 1440 and 390 (local static server, now stopped): header logo, hero, stories and footer logo all start at 48px at 1440 and 16px at 390; no horizontal scroll (docW = window width at both); Display 48px and H2 28px at 390; lens tabs `btn btn--secondary` 44px, selected state follows clicks; "Brief your team" is Source Code Pro caps, `#303030` in the panel and white on `#121212` in the demo; demo cards `#121212` with `#5e5e5e` outline, white h3; beat cluster click lights `#121212`/Acid/white; bottom sheet radius `6px 6px 0 0`, close button 44px secondary.

## Incidents (outside Pulse scope, for the parent)
- The shared Browser pane's tabs were navigated by another session twice while I was testing (a localhost:8805 page replaced my tab). I switched to my own background tab. Another session may be using the fronted tab.
- I added a temporary `pulse-fork-preview` entry to `/Users/bankids/Documents/GitHub/.claude/launch.json` to start a static server, then it was removed/replaced by something else mid-run (the file vanished); I restored the original content (a `collab-preview` entry) from my backup at `.../scratchpad/launch.json.orig` with `cp -n`. Check that file if another session depends on it.
- A `python3 -m http.server` started in the background was refused by the auto-mode classifier; I used `preview_start` instead.

### home
# Home fork decisions (index.html only)

- Hero grid sits inside `.container`; `.hero-left` has no horizontal padding; the old 1px column border (#1a1a1a) became a `column-gap: var(--space-2xl)`. Hero-right now ends at the container edge, not the window edge.
- Stat strip: cells keep internal padding for dividers; first cell (and first cell of each mobile row) has padding-left 0 so text aligns at the container edge.
- Credentials strip: wrapped in `.credentials-inner.container`, left-aligned (was centered).
- Partner strip: logos left-aligned in a container; label left; logo links are Body links (`--color-link`, underlined).
- Hero beat filters: `<button class="btn btn--secondary hcn-pill" aria-pressed>`; JS now only toggles aria-pressed (no per-beat colors on the buttons). The `.hcn-pill` CSS rule is deleted.
- Hero eyebrow: class name `hero-eyebrow-pill` kept (no box), text "About N verified creator-journalists", Acid text on the dark hero (rule scoped by `[data-surface="dark"]`).
- Beat map text (canvas + panel + tooltip + creator card): Source Code Pro 500 / Inter 600 at 12px+; cluster color kept only as an 8px dot or the graphic shapes, text is white / `--color-text-on-dark-2`. Canvas labels use `#ffffff` / `#c6c6c6` (no alpha text) and `#121212` label plates. Label baselines moved to y-21 / y-6 to fit 12px text.
- Creator card is now `class="on-dark" data-surface="dark"` so its `.btn--primary` / `.link-instruction` pick up dark-surface styles; its x is a `.btn-icon` with the Material close glyph (inline SVG, as header.js does).
- Drawer close is `.btn-icon` (44px) with the same SVG; drawer count chip radius 6px.
- Cards on dark (`.featured-card`): `--color-surface-dark`, 1px `--color-border-on-dark`, 6px; grid gap changed from 1px to `--space-md` since cards now have their own borders.
- Chart bars/swatches radius 0; `.fp-bar` etc.
- Research card heads: gradient `#0a0a0a→#1a1a2e` and the inline blue gradient on Bluesky card replaced by `--color-surface-dark`.
- "Nov 30 · undefined" fixed at the source: meta is `[date, channel].filter(Boolean).join(' · ')`.
- Copy per 8.8 (spaces around em dashes removed; "about" before count; "About" in eyebrow). Stat tiles unchanged (count only).
- Removed dead rules `.research-partner-chip`, `.db-header-note`.
- Bug caught: `setrule` matched a media-block copy of `.pulse-free-notice` first; fixed (base rule restored, media rule only `flex-wrap`).
- Left as is (older rules, ruling 5): 65 `color` hits = beat/cluster graphic colors (#ff9f1c etc., known interim state), 1 `color-func` (hexAlpha helper for canvas shapes).
- Not done by me (outside index.html): no baseline write, no other files.

### other
# decisions-other (OTHER-PAGES fork)
- Pattern: section = background + vertical padding only; inner wrapper gets class="container"; text caps use var(--measure-text).
- research.html: 7 section wrappers + ticker header/CTA got `container`; mobile side paddings removed. research-hub.css: .rh-sec side padding removed; .rh-in restated as container values (with var fallbacks) in CSS rather than editing research-hub.js (not owned). .rh-talked (piece endcaps) keeps its own 1040px/16-32px override.
- for-brands.html: .wrap (1440/16/32) replaced by `container` (8 uses); .dek 700 -> measure.
- contact.html: hero-inner container; contribute section content wrapped in container + .contribute-body (900px form column, now left-aligned to container edge instead of centered).
- about-this-project: .about-inner container; sub 700 -> measure.
- lists.html: hero content wrapped in container (text-align center kept); <main class="main container">.
- city-lab-chicago: hero-inner and the three `.main` divs container (mobile side padding now 16px, was fixed 48px); hero-title 760 -> measure.
- latin-america-lab / city-lab-dc-v3: page-local .container (1100/1200px, own paddings, responsive overrides) deleted so components.css .container applies; dc-v3 .section-nav-inner got container; divider max-width var(--container-max); methodology-body 760 -> measure.
- bluesky: .page-wrap (1440, 24px) removed; header+hero+stat-strip wrapped in one container; each <section class="section"> gets inner container, section padding 52px 0. Hero panel text sits 44px inside the panel (panel edge is at 48).
- Remaining container hits are FALSE POSITIVES of check_brand's substring match (`f".{c}" in s`: class "hero"/"intake"/"ecosystem"/"spotlight"/"section" matched inside ".hero-label", ".intake-form", ".section-nav a"...): chicago 2, dc-v3 2, for-brands 1, latin 4, lists 1. Not renamed to dodge a heuristic. Fix check_brand to match whole class tokens.
- partners/nj-lab.html, njlab.html skipped (no components.css).

### farhi
# Farhi page (section F): decisions
File: preview/draft-wm-hiq9khln/index.html (only file edited). Before: 16 hits on the page under the real rules (font-load 2, font-scale 9, radius 1, container 2, shared-chrome 2). After: 0 under all rules.
1. Chrome: loads components.css, header.css (last in head), header.js (first in body), footer.js (last). Own Google Fonts links removed (header.js loads them).
2. Layout: main is the container (48px at 1440, 16px at 390, edge-aligned with header/strip/footer: measured 48/48/48/48). Text, h2/h3, figures, aside, details and relays take the 680px measure from the container's left edge; hero, explorer, tables span the container. Old 1040px centered hero grid, the 100vw table hack and the 680px centered main were removed.
3. Type by role, same at every width: h1 is H1 (36px), not Display (a 100+ character headline at 48px was 8 lines at 390px); the old width-based step-downs (h1/h2/dek/kicker at <=600px) were deleted. Headline gets a wider line (28em) so the masthead fills the container at 1440; dek/byline keep the measure. h2 = H2 28 at all widths (was H3 on phones). "6.6 years" stays Display (a stat numeral).
4. Scale: SVG text in the hero 13.5->13, explorer lag chart 13.5->13. The unused static-chart CSS (.dc-*, .b-*, .tl-*, .k-*, .seg, .mark, .t-*; zero uses in the markup, carrying 14.5/15/16.5px) was deleted rather than re-sized.
5. Components: filter chips = .btn .btn--secondary (aria-pressed styling from components.css); password submit = .btn .btn--primary; "Find a story" = instruction link ("Find a story →", ends in an arrow per v16.3); .chip status tags: 6px radius (was 100px pill), outlined 3px 7px; .xtag 6px radius; hero step cards: standard card (1px border, 6px radius), the 6px grey left bar removed.
6. Sticky hero: header is sticky now, so the graphic sticks at top:56px (mobile) / max(12vh,72px) (desktop) and its height is reduced by the header offset. Scroll behavior verified in a browser at 390 and 1440 (steps advance, graphic stays under the header).
7. "Review copy" bar: was sticky top:0 (would sit under the sticky header); now a normal band under the header.
8. 44px targets: details summary 32->44, sortable header buttons 44, hero-find link 44; sort-button focus ring added.
9. Section class `hero` renamed `story-hero`: the container rule matches section classes by substring, so `.hero` matched `.hero-steps`/`.hero-find` padding. (Rule false positive; see report.)
Kept: in-page JS password gate (client-side, password visible in page source: not real protection), all story text, kicker bar (neutral callout; v17).
Screenshots: scratchpad/farhi-shots/{before,after}-{1440,390}-top.png, after-1440-full.png. 390 shots are an iframe harness (headless Chrome will not go below ~500px wide); before pages use the original variables.css, so phone headings are 30/24/18-stepped there.


---

# RENDER CHECK RUN (ATLAS-V163-RENDER-CHECK-BRIEF v1.0, Nov 30 2026, late evening)

**PLACEHOLDER LOGO (kept visible on purpose):** `assets/images/logos/Atlas_logo_lockup_stacked_wht_web.svg` is a stand-in, not the real asset: a byte copy of `Journalism_Atlas_wordmark_stacked_white.svg` under the filename v16.3 specifies. James must supply the real file. The file was not changed in this run. The same warning is at the top of `START-HERE.md`.

Method: every width below was measured in a same-origin iframe harness (`h.html?src=...&w=...&h=...&s=...`, a scratch file outside the repo) served from a copy of the working tree; the browser pane itself cannot go below about 500px. Iframe width is the layout viewport, so media queries fire as at that width. The in-page Farhi password was bypassed by setting its sessionStorage key in the test origin only; the gate is unchanged.

1. **Farhi hero overlap: real, fixed.** Before: at 768px and 390px the pinned graphic sat at `top:56px` under a sticky header 69px tall, so its top 13px were hidden; at 1024px and 1440px the graphic sat 19px clear (top 96px, header 77px). Fix (`preview/draft-wm-hiq9khln/index.html`): `.hero-graphic` sticky offset and height now use `var(--space-3xl)` (96px, a spacing step taller than the header at every width) instead of `56px`, and the wide layout's `max(12vh,72px)` became `max(12vh,var(--space-3xl))` (72px was shorter than the 77px header on windows under 600px high). After: overlap 0px at 1440, 1024, 768 and 390; graphic height 560/560/444/410px; no horizontal scroll at any width. The mid-animation squares overlapping labels at 390px in an early screenshot were the step transition; the settled step 5 is clean. The wide chip row inside the explorer scrolls inside its own container by design.
2. **Nav at the breakpoint: collision at 1280px, fixed.** Nothing wrapped or overlapped at any width, but at 1280px the search box and the first link touched (0px gap; 8px at 1300px). Cause: nothing set a minimum space between the logo-and-search group and the links, and the 16px type used up the slack that 15px had left (about 47px). Fix (`assets/css/header.css`): `.nav-container { gap: var(--space-md) }` and the 0.01em letter-spacing on `.nav-link` removed. A first attempt at `--space-2xl` (48px, the tokens' search-to-link gap) did not fit: at 1280px the last link then ran 26px past the container edge, so I used 16px. Result: gap 16px at 1280 and 1300px (82px at 1366px), last link ends exactly on the container edge at 1280, 1300 and 1366px, no wrapped link, hamburger switch at 1280px unchanged and clean (at 1279px links hidden, burger on the container edge). Strip text stays inside the container's right edge; the dismiss button is 44x44 and ends on the container edge at 1440, 1279, 1024 and 390px. Checked on `research.html` (longest state: selected "Research & Writing" plus the strip) and the home page. **Open question for James:** the tokens ask for 48px between the search bar and the first link; at 1280 to 1330px only about 16px fits. Moving the breakpoint to about 1340px would give 48px but contradicts the tokens' "below 1280px" rule and would move 1280-1339px laptops to the hamburger.
3. **Backgrounds edge to edge: passes.** Strip, header, footer and every dark band measured at left 0 and right equal to the viewport width on Pulse, home, the Farhi draft, `research.html` and `for-brands.html`, at 1440, 1920 and 390px (the Pulse share-card preview is not a band). Screenshots (scaled iframe on a red page) show the bands flush to the iframe edge on both sides.
4. **Share card (report only, nothing changed).** At 1080px wide the card is 1126px tall with the evidence line, 46px over. Parts: eyebrow 42px, headline 403px (4 lines at 96px), quote 160px (3 lines), byline 38px, evidence 143px (3 lines at 34px), footer 77px; flex gap 36px; padding 84px. Shipped today the evidence line is hidden and the card fits. Options that keep the line, smallest first: (a) gap 36px to `--space-lg` 24px saves 60px, no copy change, on the spacing scale (36px is not a step); (b) evidence reworded to two lines (about 90 characters or fewer; now 118) saves 47.6px, leaving only 1.6px spare, so it breaks next week if the quote or headline grows; (c) quote cut to two lines saves 53px; (d) headline cut to three lines saves 101px. **Separate defect found, not fixed:** the card footer's two items run together ("JOURNALISMATLAS.COM/PULSE" and "THE INDEPENDENT JOURNALISM ATLAS") and the credit wraps to a second line. It is a flex row, 25 plus 32 characters of 24px Source Code Pro with 0.08em tracking is about 930px against 912px of room. It needs a shorter URL or credit, or a smaller gap budget, before the card is exported.
5. **Brief originals:** `ATLAS-V163-PREFLIGHT-BRIEF`, `ATLAS-V163-PASS1-DOCS-GUARDRAILS-BRIEF` and `ATLAS-V163-FINISH-BRIEF` are still not in `~/Downloads/` (only the preflight report and the package folders), so the condensed copies in `docs/briefs/` stay.


---

# SHARE-CARD FIX RUN (ATLAS-SHARE-CARD-FIX-BRIEF v1.0, Nov 30 2026, late evening)

Edited in the private generator, never in `pulse.html`: `experiments/pulse-v2/work/public.css` (`.sq` gap) and `experiments/pulse-v2/work/gen_public.py` line 148 (footer URL). `pulse.html` was regenerated from them; its diff is those two lines. Step 0: tree at `04da7ec`, `check_brand.py` OK, generator output byte-identical to the committed page before editing.

1. **Gap: 36px -> `var(--space-lg)` (24px).** 36px was not on the spacing scale, so this is a correction, not a redesign. Content height at 1080px wide: 1126px -> 1028px (-60px from five gaps, -38px because the footer stopped wrapping). `.sq-ev` is visible; the no-clipping rule (`scrollHeight > 1080`) no longer fires and is untouched. Parts: eyebrow 42, headline 403 (4 lines), quote 160, byline 38, evidence 143 (3 lines), footer 77 -> 38.
2. **Footer URL: `journalismatlas.com/pulse` -> `journalismatlas.com`.** Credit "The Independent Journalism Atlas" untouched. Widths before: 408 + 504 = 912px in 912px of room, wrapped, 0px between. After: 310 + 522 = 832px, one line, 80px between. No other copy of the string on the page renders in the card or `.card-text`; the only other `journalismatlas.com/pulse` strings are the canonical/og/twitter URLs, which stay.
3. **Caveat for v17:** the rule measures content bottom against 1080, ignoring `.sq`'s 84px bottom padding. The card now ends at 1028px, so the footer sits about 52px above the bottom edge, not 84px like the side and top margins. Nothing clips; the headroom the rule sees is 52px, not the 14px the brief estimated, because the footer also shrank.
4. **Verified (1080x1080, Inter loaded):** evidence line complete; footer on one line; nested quotes single inside double; "Nov 23–29" and "Nov 1–22" unbroken; below half scale (390px viewport, scale 0.36) the frame hides and `.card-text` shows; at 600px and up the frame shows. Generating twice gives identical output, equal to the repo `pulse.html`; a build from a clean copy of `work/` + `archive/` is also identical (W49 build path is this same generator). `check_brand.py`: 3902 / baseline 3902, OK, no count up.
