# Start here — open decisions

> **PLACEHOLDER LOGO IN THE FOOTER (added 2026-11-30):** `assets/images/logos/Atlas_logo_lockup_stacked_wht_web.svg` is NOT the real asset. It is a stand-in: a byte copy of the old `Journalism_Atlas_wordmark_stacked_white.svg` saved under the filename v16.3 specifies, so the footer path is correct. James needs to supply the real file and replace it. Until then the footer looks exactly as it did before v16.3.

*Updated 2026-10-31 (sweep). Delete an item when it is resolved.*

Design rules: DESIGN-TOKENS-v16.3.md. Open design questions for James live in docs/design/v15-session-2/JAMES-OPEN-ITEMS.md.

## v16.3 rollout: what's open (added 2026-11-30)
v16.3 shipped to production Nov 30 (commits `04da7ec`, `dcaa103`; `main` auto-deploys). Owner in brackets. Record: `DECISIONS-MADE-V163.md`, `LEAVE-OFF-LOG.md` (private repo).
- **Nav gap at 1280px [James]:** tokens ask 48px between search and first link; only about 16px fits at 1280 to 1330px (16px ships; 48px overflows the container by 26px). Moving the breakpoint to about 1340px would give 48px but contradicts "below 1280px". Detail: `DECISIONS-MADE-V163.md`, render check item 2.
- **`PROJECT-INSTRUCTIONS-v4.3.md` never sent [James]:** named in his outline, not among the five files received. The project instructions on file may not match v16.3.
- **36 public pages still fail `shared-chrome` [its own project]** (11 load neither `header.js` nor `footer.js`, 25 build their own footer). They sit in the baseline. List and reasons: `docs/briefs/V163-WORKING-INVENTORY.md` section 5.
- **`--touch-target-min` (44px)** is only in the tokens' prose [James]: ask him to carry it in a CSS block in v16.4 (`check_brand.py` checks it as a named extra).
- **`font-load` carve-out** for the three local-only fallback `@font-face` rules in `variables.css` is provisional [James]: pending his own exception.
- **`watershed/` redefines four colours inline** (`--color-text #303036`, `--color-text-secondary #5e5e64`, `--color-text-on-dark-2` and `--color-border #c6c6cd`); `var-drift` only checks `variables.css`.
- **`ATLAS-EDITORIAL-STYLE-v1.md` [James/Justin]** still names v16.2 / v5.2 in six places.
- **Footer logo** `Atlas_logo_lockup_stacked_wht_web.svg` is a stand-in copy [James owes the real file].
- **Pulse share card [James, v17]:** fixed Nov 30 (gap 36px -> `--space-lg`, footer URL shortened): the W48 card is 1028px of content and carries its evidence line; the no-clipping rule stays as fallback. For v17: (a) decide whether the card's 96/38/34/26/24px sizes become a defined export scale instead of an interim allowance; (b) the clip rule ignores the 84px bottom padding, so the footer sits ~52px from the bottom edge, not 84px; consider measuring against 1080 minus padding.
- **Farhi draft [Justin]:** the in-page password gate is client-side (password visible in the source); it is not real protection. The page is live at its unguessable URL and its design changed Nov 30: whoever has that URL now sees the redesigned page.
- **N&N report header [James]:** the exceptions register says "its own header and footer", but the report now follows the shared header alignment (it loads the shared `header.css`/`header.js`).
- **v17 items** the tokens defer: category-colour beat tags, the share-card spec, a callout/quote-bar component, a dark-mode decision.
- **Nine pages not converted to the container [its own project; `partners/nj-lab.html` / `njlab.html` need `components.css` first]:** `partners/nj-lab.html`, `partners/njlab.html` (no `components.css`), `watershed/*` (editorial column), and the 36 pages above; all baselined.

## For Justin
- **v16 install, to finish (2026-10-27):** CODEOWNERS and James's GitHub review: Deferred until after the v16.1 level-set (DESIGN-TOKENS-v16.3.md § Enforcement, item 3). Do the GitHub and Cloudflare steps in the install brief's Part E; check the first Cloudflare build log shows the brand check printing OK (or a SKIPPED warning, which means Python is missing).
- **Brand-check burn-down (approved):** order is `index.html`, `pulse.html`, `city-lab-chicago.html`, then by count; Chicago is not exempt. Each fix regenerates `scripts/brand-baseline.json` in the same change.
- **v16.1 level-set:** `docs/briefs/Atlas-v16.1-Level-Set-Pulse-For-Brands-2026-11.md` (PR 1 foundation, PR 2 For Brands, PR 3 Pulse). The provisional rules are withdrawn.
- **TIJA LLC GitHub organization and the repo going private:** see the repo-visibility brief.
- **Logos:** header swap done (blk/wht wired, default white). `Atlas_logo_lockup_stacked_wht_web.svg` now exists as a byte copy of `Journalism_Atlas_wordmark_stacked_white.svg` (stand-in; James to supply the real file). The old header SVG (`Journalism_Atlas_wordmark_horizontal_lockup_black.svg`) is now unreferenced and can be deleted.
- **Partner pages have a 72px empty band above the header** (`body { padding-top: 72px }`, pre-existing; the nav is sticky now). Remove the padding?
- **22 pages without `variables.css`** (14 hardcode a green). They were skipped everywhere. Fix = link `variables.css` (visible change) or hardcode v14 colors. Includes `partners/nj-lab.html` / `njlab.html`, whose link is a relative path that 404s. Lists: `docs/V14-STEP2I-2026-10-06.md`, `docs/V14-RESIDUAL-GREENS-2026-10-06.md`.
- **~95 static greens could not be measured** (hover/active/JS-rendered/shared rules; listed with proposed fixes, group C of the residual TSV). Mostly on dark pages; probably compliant.
- **27 JS-set greens** (chart palettes, canvas strokes): listed, not changed.
- `Atlas-Long-Form-Report-Template-2026-09.md` is not in this repo; it needs the white sub-nav spec.
- **`coming` status contract (after N&N launch):** `docs/RESEARCH-SOCIAL-POSTING.md` says `coming` renders "Coming <date>", but `assets/js/research-hub.js:162` only handles `placeholder`. Decide which is the contract and fix the other.

- **Launch and cleanup decisions** for Nodes and Networks, the cleanup plan, and the thread registry are tracked in the private repo: `ops/DECISIONS-QUEUE.md`, `ops/THREADS.md`.

## SmartNews page (added 2026-10-19; see `docs/briefs/smartnews/SMARTNEWS-PAGE-REPORT-v1.0.md`)
- **Form backend:** built for option A (Apps Script → Sheet). Deploy `docs/briefs/smartnews/intake-apps-script.gs`, paste the URL into `FORM_ENDPOINT`, submit one test row. B (Pages Function + D1/KV) and C (Tally/Typeform) were not built.
- **Cohort order and status:** alphabetical. Fleisher's signature and Palmeri's two open questions (do paywalled pieces count toward five a month; what if she falls short) are open, so both are `pending` and hidden. **Cillizza needs prior approval before the page is ungated.**
- **Bernstein's banner:** newsletter name and whether co-writers are named (`[NEWSLETTER NAME]`, `[CO-WRITERS?]`). Ask Ryan. GPBP is not expanded anywhere.
- **Release date, dateline, launch date** are open.
- **URL:** `partners/smartnews` (default on ungate, via `git mv`) vs `/smartnews` with a redirect.
- **Template:** should this become the reusable "partner announcement" template? Recommendation: after the second partner.
- **Brand guide:** resolved. `ATLAS-BRAND-GUIDE-v5.3.md`, `DESIGN-TOKENS-v16.3.md` and `ATLAS-EDITORIAL-STYLE-v1.md` live in `docs/design/`; earlier versions (v3, v4, v14, v15, v16.1 and v16.2 tokens, v5.1 and v5.2 brand guides) are in `docs/design/archive/`.
- **Before ungating:** deploy the Apps Script, submit one real test application and confirm the row lands in the Sheet (the form posts with `no-cors` and shows success even when the endpoint is broken).
- **For James:** twelve items in `docs/briefs/smartnews/REVIEW-NOTES-JAMES.md`, including error-text contrast (4.3:1) and the header search field at 390 px.
