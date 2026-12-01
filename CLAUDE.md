# Atlas — Claude Code Session Guide

*Project: Independent Journalism Atlas (journalismatlas.com)*
*Owner: Justin (product, structure, copy, build) | Design rules: locked in docs/design/DESIGN-TOKENS-v16.3.md, owned by James (james@journalismatlas.com)*

*Last updated: November 30, 2026 (design references: tokens v16.3, brand guide v5.3, editorial style v1; earlier: N&N preview row)*

**Read at session start:** This file + `WORKFLOW.md` (decision authority, "done" definition, Chat→Code handoff protocol, deploy process).

---

## Session Behavior

### Tone

- No sycophantic openers ("Great question!", "I'd be happy to help with that!", "Absolutely!")
- No restating the request back before answering
- No hedging on calls already settled by this file, `docs/design/DESIGN-TOKENS-v16.3.md`, or `james-design-principles.md` — state the answer, cite the rule, move on
- Flag genuine ambiguity once, briefly, then proceed with the most reasonable interpretation rather than stalling

### Required reading order

| File | When |
|------|------|
| `CLAUDE.md` (this file) | Always |
| `docs/design/CLAUDE-DESIGN-RULES.md` | Before any CSS, styling, inline styles, chart or canvas work. Read first; it overrides this file on design |
| `docs/design/DESIGN-TOKENS-v16.3.md` | Before any CSS, styling, markup with inline styles, chart or canvas work. Read **Governance, Locks and Exceptions** first |
| `docs/design/ATLAS-EDITORIAL-STYLE-v1.md` | Before writing or editing copy for essays, long-form reports, Field Studies, Field Reports or Lab Notes (headlines, numbers, titles of works, punctuation) |
| `docs/design/ATLAS-BRAND-GUIDE-v5.3.md` | Before writing any user-facing copy (voice, self-description, em dash style, database-size wording) |
| `_reference/james-design-principles.md` | Before any visual/component decision |
| `CURRENT_STATE.md` (this repo) | Always, for site/deploy/subagent state |
| `journalism-atlas-private/runryan/DATA-OPS-PROTOCOL.md` (canonical; the copy in this repo is only a pointer) | Before touching `creators-master.csv`, intake, or any pipeline script |

**Note (added July 7, 2026 — filesystem audit; path updated 2026-09-03):** `CURRENT_STATE.md` in this repo covers site/deploy/subagent state only. Data-pipeline and spidering state lives in a *different* file with the same name, now at `journalism-atlas-private/spidering/00-unsorted/CURRENT_STATE.md` (moved 2026-09-03 from the old untracked `~/Documents/Atlas Spidering/sessions/` location, which no longer exists — see "External file locations" below). Read whichever one matches the task; they are not duplicates of each other.

### Session close-out

- Update `CURRENT_STATE.md` before ending any session that changed data, pipeline state, or in-flight work — even if not explicitly asked
- Note new out-of-scope items or blockers discovered mid-session in `CURRENT_STATE.md`, not just in chat

### Role-scoped subagents

- **`ryan-dataops`** (`.claude/agents/ryan-dataops.md`, this repo) — Ryan's data-ops lane: `creators-master.csv`, `atlas-private-columns.csv`, and `journalism-atlas-private/runryan/DATA-OPS-PROTOCOL.md`. No Bash tool (hard block on running any script, including `atlas_groups.py`/`atlas_append.py`). No git push.
- **`liz-editorial`** (`.claude/agents/liz-editorial.md`, now inside `journalism-atlas-private/spidering/.claude/agents/`, not this repo) — rebuilt July 7, 2026 with full read access (Read/Grep/Glob) across this repo, `journalism-atlas-private`, and (as of 2026-09-03) the now-merged spidering content, all in one repo. No Bash, Write, or Edit tool — read and analyze only. No Shadow Lists or rejection-notes access — both are canonical Google Sheets and no Sheets connector exists in this environment (see `CURRENT_STATE.md`).
- Scoping for these subagents is enforced by their prompt instructions and by which tools are granted (e.g. omitting Bash) — not by a filesystem ACL. Treat the "in scope" file lists as a convention the subagent is instructed to follow, not a hard sandbox.

---

## Project Overview

A vanilla JS static HTML site. No npm, no React, no bundler. All pages are single HTML files deployed to Cloudflare Pages via GitHub auto-deploy. Data lives in `assets/data/` as JSON. The only build step is `build-dist.sh`, a copy-only allowlist that publishes just the site files (see Deploy).

**Stack:** HTML + CSS + Vanilla JS. CSS custom properties for design tokens. No preprocessors. D3 v7 is present for specific visualizations but is not the general rendering approach — most page UI is vanilla JS.

**Deploy:** Push to GitHub → Cloudflare auto-deploys. Justin pushes via GitHub Desktop (not CLI). Cloudflare runs `sh build-dist.sh` and publishes only `dist/`. Anything not listed in `build-dist.sh` (docs, scripts, `pipeline/`, `.md`, `.py`, the master CSV, snapshots, `_deprecated/`) is never public. **If you add a new top-level folder, page type, or fetched data file, add it to `build-dist.sh` or it will 404 live.**

---

## Design System

**Design rules are locked to v16 and live in `docs/design/CLAUDE-DESIGN-RULES.md`. Read it before any styling work.** Never pick a design value; apply briefs by role; undefined means unbuilt. That file wins over anything in this section.

All visual implementation references `docs/design/DESIGN-TOKENS-v16.3.md` as the single source of truth (v14 is archived in `docs/design/archive/`). Brand voice and strategy: `docs/design/ATLAS-BRAND-GUIDE-v5.3.md`. The CSS implementation of the tokens lives in `assets/css/variables.css`, the canonical token file, loaded before all other stylesheets.

**v15/v16 rollout status.** v16 adds no visual values; it locks v15 and adds the type rules above. The type work is in docs/briefs/Atlas-Type-Consolidation-Brief-2026-10.md. Until a stage ships, live pages can still show the old look; the brand check's baseline records what's left, and new work may not add to it. v15 is being applied in stages, scoped in `docs/design/v15-discovery/V15-SCOPE-BUCKETS.md`. The rules below describe the target. Until a stage has shipped, live pages can still show the old look (for example Acid-at-rest buttons, pill tags and DM Mono/JetBrains Mono labels). When a rule and a page disagree, the rule wins for new work; don't "fix" old pages outside the stage being worked.

**Built in Session 2 (Oct 23, 2026; committed locally, not yet pushed; details in `docs/design/v15-session-2/V15-SESSION-2-REPORT.md`):** `assets/css/components.css` (`.btn--primary`, `.btn--secondary`, `.btn-icon`, `.link-instruction`, `.link-body`, global focus rings, `.on-dark` surfaces), `components.js` (selected ARIA), header nav states with `aria-current`, white footer links, report "Jump to" restyle. Buttons now rest gray/outlined and turn Acid on hover; the live site still shows the old look until that push.

**Shipped so far:** Neutral gray scale on the public pages (role variables repointed; Cool hexes in page chrome replaced by role variables; Cool kept in graphics). Weights 800 and 900 retired on the public pages (700 instead; the D3 text in `assets/js/main.js` and the self-contained `teamdmv` page still use them).

**Do not infer or improvise colors, type sizes, spacing, or component states — look them up.**

**Designer's principles:** James Bareham's 15 web design principles live at `_reference/james-design-principles.md`. Read this before making any structural or layout decisions. Key principles that come up constantly: The Explanation Principle (every module needs a narrative entry point), The Surface Hierarchy Principle (dark = stage, light = workspace), The Placeholder Principle (no empty states in public-facing design), and The Tool Principle (every element must serve the user's task).

### Non-negotiable rules (memorize these)

- **Exceptions (v16.3): public means every rule.** Every page anyone can reach follows every rule, previews and unlisted pages included. A page keeps an exception only if it is a co-branded project named by path in the tokens (today: Nodes and Networks, `nn/` and its preview paths) or is password-protected when v16.3 deploys. `atlas-portal/google-form-template.html` (Roboto) is exempt **conditionally**: only if it is password-protected at deploy; otherwise it follows every rule. Until that is settled, `check_brand.py` still exempts it.
- **No phone step-down (v16.3).** Headings and every other type level are full size at every width: no `--text-*` change by screen width, no "phone Display size" interim. (`variables.css` still carries the old 768px block until the cleanup pass removes it; do not rely on it.)
- **One container (v16.3).** Content sits in a 1440px container with 48px side padding at 768px and wider and 16px below; backgrounds run edge to edge; the 680px measure caps running text.
- **Pulse is generated.** `pulse.html` is produced by `experiments/pulse-v2/work/gen_public.py` in the private repo (`journalism-atlas-private`), and part of its CSS comes from a hardcoded line slice (`splitlines()[588:641]` and a bottom-sheet slice) of `experiments/pulse-v2/archive/pulse-v1-archive.html`. **Never hand-edit `pulse.html`**: the next build overwrites it. Change the generator or its sources, rebuild, and check the output byte for byte. The Monday 5:00 AM job does not write `pulse.html` (`pipelines/pulse/pulse_paths.py` refuses it); it does rewrite the snapshot block and `data-pulse-fallback` text in `index.html`, so keep those attributes.

- **Green means interaction (docs/design/DESIGN-TOKENS-v16.3.md § Component States).** Buttons, tags, instruction links and nav rest in monotones. Green appears on hover, press and selected. The only things that rest in green are body links on light surfaces (Dark Olive, underlined) and eyebrows on dark surfaces (Acid allowed).
  - **Acid `#ceff00`:** hover, press and selected. **Fill only on light surfaces** (black text on top); fills, text, underlines and icons on dark. Never a success signal. No per-composition limit.
  - **Lime `#97d600`:** keyboard focus ring on dark surfaces only. Not a hover color. Not used on light.
  - **Dark Olive `#5d7400`:** the green for text, icons, underlines and thin strokes on light surfaces (hover and selected text, current nav item, body links, focus ring). Never a fill, button background or hover fill. Not used on dark (4.0:1 on black).
  - **Focus ring follows the surface:** Lime on dark, Dark Olive on light; `2px`, offset `2px`.
  - **Buttons:** two styles, both 44px, 6px radius, Inter 600 15px, sentence case. Primary: step-6 fill, white text, step-5 outline (step-4 on dark); selected = white. Secondary (filters, repeated options): outline only; selected = black (white on dark). Both turn Acid on hover and press.
  - **Links:** instruction links are Source Code Pro 500 13px caps ending in ` →` (step 6 → Dark Olive underlined; white → Acid underlined). Body links are Dark Olive underlined on light (hover black) and white underlined on dark (hover Acid). Variables `--color-link` / `--color-link-on-dark`.
  - **Tags:** Source Code Pro 500 12px caps, 0.08em, fill or outline never both, never clickable, no hover. Beat tags show no dot and carry no color until the category-color project ships (v16.3 § Tags and Labels).
  - **No color coding by section or content type.**
  - **Migration state:** primitives `--color-acid` / `--color-lime` / `--color-olive` exist and role variables point at them. `--color-hover` still resolves to Lime until the green-model stage; v15 makes it an alias of Acid. Migrate each use by role; never repoint `--color-accent` in place without checking its uses.
- **Gray scales (v15):** the website uses the **Neutral** scale (`--gray-neutral-*`) for every semantic gray role, through the role variables (`--color-bg`, `--color-text`, `--color-text-secondary`, `--color-muted`, `--color-border`, `--color-text-on-dark-2`, `--color-border-on-dark`, `--color-surface`, `--color-surface-dark`, `--color-heading`). Use the role variable, not a hex. **Cool** (`--gray-cool-*`) is for graphics only (charts, infographics, illustrations); an embedded graphic counts as its own surface. Don't mix scales on one surface.
- **Site header = `#ffffff` on every page (v16.3: the black header is retired).** There is no `data-header-theme`; the logo is always `Atlas_logo_lockup_horizontal_blk_web.svg`. Nav text is step 6 or 8; hover is underlined; selected (current page) is Dark Olive with a 2px underline, offset 8px. The header and footer come from `header.js` and `footer.js` on every public page and are never restyled. The phone menu lists exactly the desktop nav items. (Until the cleanup pass ships, `header.js` still contains the old theme code; do not use it.)
- **Material Symbols Outlined only.** Filled only for active toggle/action icons (save, follow, bookmark). Navigation and section icons stay outlined at every state.
- **4px base spacing unit:** xs 4 / sm 8 / md 16 / lg 24 / xl 32 / 2xl 48 / 3xl 96.
- **Border radius: 6px for everything rectangular** (cards, buttons, inputs, tags, badges). Pills are retired. `50%` only for photos, avatars and status dots.

### CSS token architecture

```
assets/css/variables.css   ← THE canonical token file (implements docs/design/DESIGN-TOKENS-v16.3.md)
assets/css/header.css      ← Shared site header + footer wordmark styles (all pages)
assets/css/main.css        ← Used by search.html
assets/css/animations.css  ← Standalone animation keyframes
```

**Load order in every page `<head>`:**
```html
<link rel="stylesheet" href="assets/css/variables.css">  <!-- FIRST -->
<!-- page inline <style> block (if any) -->
<link rel="stylesheet" href="/assets/css/header.css">    <!-- LAST in <head> — overrides inline nav CSS -->
```

`header.css` uses absolute paths (`/assets/...`) and must be the last stylesheet in `<head>` so it wins cascade over any inline nav styles.

**Shared header component:**
The site header is injected via `assets/js/header.js` — a self-contained script that:
- Inserts the `<nav class="top-nav">` HTML as the first element in `<body>`
- Wires up mobile menu, scroll-shrink, and search navigation
- Loads the site fonts for every page: Inter 400/600/700 roman and italic (plus Inter 500 roman, kept loaded only so older text does not shift; no new Inter 500 anywhere, existing uses sit in the brand-check baseline until the level-set), Source Code Pro 500 (upright only) and Material Symbols Outlined (DESIGN-TOKENS-v16.3.md § Font Loading). Pages don't add their own font links; editorial article pages also load Merriweather.

`header.js` is loaded as the **first** `<script>` tag in `<body>` on every page. Do not duplicate nav HTML manually — edit `header.js` to change nav content.

Pages with inline `<style>` blocks (partners/*.html, city-lab-chicago.html, latin-america-lab.html) link variables.css before their inline block, and header.css after it (before `</head>`).

### How to use docs/design/DESIGN-TOKENS-v16.3.md in a session

Before writing any CSS or styling-related code, read the relevant section of `docs/design/DESIGN-TOKENS-v16.3.md`. Reference it explicitly in comments when implementing tokens:

```css
/* Interaction fill: hover, press, selected (fill only on light surfaces). docs/design/DESIGN-TOKENS-v16.3.md § Semantic Color Assignments */
--color-accent: var(--color-acid);
```

---

## URL Structure

Canonical URLs use **no `.html` extension** (Cloudflare Pages clean URLs):
- Home: `https://journalismatlas.com/`
- Root pages: `https://journalismatlas.com/[stem]` (e.g. `/who-we-are`, `/research`)
- Partner pages: `https://journalismatlas.com/partners/[slug]`

`og:url`, `og:canonical`, and Twitter meta tags must match these clean URLs — no `.html` suffix.

Redirects live in `_redirects` at repo root (Cloudflare Pages format).

---

## Partner Page Naming Convention

All partner pages live in `partners/` subdirectory. Format: `partners/[slug].html` → `/partners/[slug]`.

```
partners/[curator-slug].html

Examples:
  partners/cillizza.html        Chris Cillizza
  partners/ahp.html             Anne Helen Petersen
  partners/icfj.html            ICFJ (institutional)
  partners/grist.html           Grist / Jess Stahl
  partners/chicago-tribune.html (institutional, city-specific)
  partners/dc-lab.html          (DC City Lab partner variant)

Slug rules:
  - Lowercase, hyphen-separated
  - For individuals: last name preferred (cillizza, petersen → ahp)
  - For institutions: org name abbreviated (icfj, grist, npr)
  - For city-specific partners: city + org (dc-dcist, chicago-wbez)
  - Never include version numbers in production filenames
```

Shell template at `partners/_shell.html` (internal, not public-facing). To spin up a new partner page: copy `_shell.html` → `partners/[slug].html`, fill in `PARTNER_CONFIG`, push.

Old root-level partner URLs redirect to new paths via `_redirects` at repo root.

---

## Data Pipeline

`creators-master.csv` → `node convert.js` → `creators-data.json` (live site reads this).

See `journalism-atlas-private/runryan/DATA-OPS-PROTOCOL.md` for migration steps, how to add bespoke creators, and how to keep Ryan's master in sync.

---

## External file locations (updated July 7, 2026 — private repo setup)

Four locations now exist. Don't assume file paths from older briefs still hold — this map was verified against disk, not carried forward from memory.

| Location | What lives there | Tracked? |
|---|---|---|
| `journalism-atlas/` (this repo) | Production site, deploy docs, pipeline scripts (`pipeline/`) | Git, deploys to Cloudflare (public) |
| `journalism-atlas-private/` (github.com/bankonjustin/journalism-atlas-private) | Editorial/reference docs (`ATLAS-EDITORIAL-STANDARDS`, `REJECTION_GUIDE`, `DATA-ROADMAP`), the live `atlas-private-columns.csv`, dated master-CSV snapshots, Ryan's `runryan/`, and (as of 2026-09-03) `spidering/` — moved in from `~/Documents/Atlas Spidering/`, see below | Git (private) — access: Justin, Ryan, Liz, James |
| `~/Downloads/` | Still holds a large accumulation of briefs, historical Mega-Database files, and design assets going back to January 2026 (categorized, not yet individually triaged — see open item below). A maintained *mirror* of `ATLAS-EDITORIAL-STANDARDS` also lives here (`ATLAS-EDITORIAL-STANDARDS-v1_4.md`) solely for `liz-editorial.md`'s hardcoded path — see `DATA-OPS-PROTOCOL.md` § "Reference doc locations." | Not tracked |

**Corrections to prior claims:** (1) Earlier docs assumed `ATLAS-EDITORIAL-STANDARDS.md` lived in this repo's `_reference/` folder — it never has. (2) As of the July 7 filesystem audit, this doc said the private repo was "proposed, not yet built" — it's since been approved and built; that recommendation is superseded by the row above.

**Still open:** `~/Downloads/` has 150+ Atlas-related files beyond what's been migrated so far, categorized at the bucket level but not individually triaged (Mega-Database, historical briefs, business/legal docs, older private-columns/master-CSV snapshots predating the private repo). A follow-up pass is expected.

`journalism-atlas/spidering/` must stay empty — confirmed empty as of this audit. Nothing spidering-related belongs there; see `journalism-atlas-private/spidering/SPIDERING_ALIGNMENT_GUIDE.md` (path updated 2026-09-03 — spidering is no longer at `~/Documents/Atlas Spidering/`, and that location no longer exists on disk).

---

## Creator Count Convention

**Never type a creator count.** The count and its as-of date are generated, and only from `creators-master.csv`.

- **Source of truth:** `node convert.js` writes `assets/data/creators-data.json` and `assets/data/site-stats.json` (`totalCreators`, `totalCreatorsLabel`, `asOf`, `asOfLabel`). `asOf` is the date the master last changed (last commit touching it, or file mtime while it has uncommitted edits). Re-run `convert.js` after every master change and commit `site-stats.json` with it.
- **Visible UI text:** `<span class="js-creator-count">{{CREATOR_COUNT}}</span>`. The runtime script replaces the span with the live count; the token is the no-JS fallback.
- **Meta/OG/Twitter tags, partner footers, any static prose:** write the token `{{CREATOR_COUNT}}` (and `{{COUNT_AS_OF}}` where a date belongs). `build-dist.sh` fills both from `site-stats.json` in `dist/` only, and fails the build if a token is left unresolved. Do not write rounded forms (`1,700+`, `1,800+`, `2,400+`) and do not paste an exact number. Source files keep the tokens, so local `serve` shows them in meta tags and no-JS text; that is expected.
- **Cluster card counts on index.html:** computed dynamically from `allCreators` by `_updateClusterCards()`; do not hardcode.
- **Pulse snapshots** (`PULSE_SNAPSHOT_*`, `pulse.html` JSON) are regenerated by the Pulse pipeline; never hand-edit them.
- **Rejected slugs:** `convert.js` runs `scripts/check-rejections.js` first and refuses to build if any slug in `journalism-atlas-private/data/rejections.csv` is in the master without a row in `journalism-atlas-private/data/readmits.csv` (`slug,date,decided_by,note`, dated after the rejection). Fix by moving the row to the hold list or adding the re-admit note. Do not bypass with `--skip-rejection-check` unless Justin says so.
- **Old figures (1,718, 1,800+, 2,432 and similar) are history, not rules.** Do not copy them from older docs or earlier pages.

---

## Homepage names come from data

**Status (Oct 26, 2026):** the homepage is temporarily back on its previous hand-typed featured, preview and exemplar cards (`index.html` restored to its pre-`3ed93d8` state), because no creator has `Featured` set yet and those slots would render empty. The Featured column and `convert.js` support stay in place. Once Ryan has set `Featured` values, re-apply the data-driven homepage from that commit and delete this note. Justin chose to keep those cards (option B) with the nine names that are not in the registry removed (Kara Swisher, Greg Sargent, Block Club Chicago, The Oaklandside, Signal Cleveland, Zeynep Tufekci, The Athletic, Richard Deitsch, Matt Levine); the Local News card therefore has no exemplars until Ryan sets `Featured`. Do not add names back by hand.

No creator names are typed on `index.html`. The featured rotation, the database-preview cards and the cluster-card exemplars render from the master's trailing `Featured` column (emitted as `featured` in `creators-data.json`). Ryan sets it: `home` puts a creator in the featured rotation and preview cards; `cluster` lets them appear as an exemplar on their cluster card (3 max per card). Tokens combine with `|` or `,`. With nothing set, those slots are hidden. Do not hand-type names or blurbs into the page, and do not set `Featured` yourself. `atlas_normalize.py` only prints a note for the extra column, but check that any script that rewrites the master keeps it.

---

## Key Constraints

- **Single deployable HTML file** — no bundler or npm, no external dependencies beyond CDNs (the only build step is the `build-dist.sh` copy allowlist)
- **City Lab pages** — inline all data as JS constants (no fetch). Hard constraint.
- **lists.html, mobile.html, search.html** — fetch() from `assets/data/creators-data.json`. Do NOT convert to inline constants (data is too large).
- **Cloudflare intercepts plain-text email** — encode as HTML entities or use `[at]` notation
- **Git push via GitHub Desktop** — never attempt `git push` from terminal
- **Clean up dead code while working** — remove dead CSS, unused classes, stale placeholder comments as they become irrelevant

---

## Page Inventory

| File | Description | Creator count | CSS approach |
|------|-------------|--------------|--------------|
| `index.html` | Homepage — hero, stat strip, cluster grid | — | `variables.css` + inline `<style>` + `header.css` |
| `search.html` | Full creator database — filters, search, card grid | live JSON, count varies by Final Clean | External: `main.css` |
| `partners/_shell.html` | Partner page shell (template) | — | Inline `<style>` |
| `partners/cillizza.html` | Chris Cillizza curated list | 17 | Inline `<style>` |
| `partners/ahp.html` | Anne Helen Petersen picks | 17 | Inline `<style>` |
| `partners/icfj.html` | ICFJ global creator list (LatAm/Africa/MENA) | 21 | Inline `<style>` |
| `partners/news-creator-corps.html` | News Creator Corps curated list | 16 | Inline `<style>` |
| `partners/joon-lee.html` | Joon Lee sports/culture picks | 14 | Inline `<style>` |
| `partners/jessica-stahl.html` | Jessica Stahl climate picks | 22 | Inline `<style>` |
| `partners/knowledge-creators.html` | Knowledge Creators edu-journalism list | 17 | Inline `<style>` |
| `partners/emily-atkin.html` | Emily Atkin climate picks | 11 | Inline `<style>` |
| `partners/natgeo.html` | NatGeo creator cohort | 8 | Inline `<style>` |
| `partners/karen-attiah.html` | Karen Attiah picks | 8 | Inline `<style>` |
| `partners/rahim-jessani.html` | Rahim Jessani / Bottom Up Media picks | 7 | Inline `<style>` |
| `partners/noah-smith.html` | Noah Smith economics picks | 8 | Inline `<style>` |
| `partners/iij.html` | Institute for Independent Journalists (IIJ) picks — built Aug 1, 2026. Published and reachable by direct URL; unlinked from nav/`partners/index.html`/`_redirects` pending confirmation of partnership next steps. Not yet documented elsewhere prior to this entry. | 122 | `variables.css` + inline `<style>` |
| `city-lab-chicago.html` | Chicago journalism ecosystem | 245+ | Inline `<style>` + inlined data |
| `preview/nodes-and-networks-f348eb08/index.html` | Preview of the ASU/Knight paper "Nodes and Networks" (v938). Unlisted, `noindex`, `/preview/` disallowed in `robots.txt`. **Generated. Don't hand-edit it.** Rebuild it with `make -C tools/preview-build preview DOCX=...` (see `tools/preview-build/preview_build_ledger.md`). Figures are inlined SVG from `paper-one-band-dataset/figures_v22/html/`. Replaced `research/nodes-and-networks.html` (retired Oct 15, 2026, now in `_deprecated/`). **No longer the current edition (Oct 31, 2026):** the old `/research/nodes-and-networks*` URLs now 301 to `/nodes-and-networks/` (`_redirects`), which is built from `nn/` (see `nn/README.md`). This preview is kept for now and is a post-launch archive candidate. | — | Inline `<style>` (v16 chrome) |
| `city-lab-dc-v3.html` | DC/DMV journalism ecosystem — "Who Covers Washington Now" | ~350 | Inline `<style>` + inlined data |
| `latin-america-lab.html` | Latin America & Caribbean creator lab (ICFJ) | — | Inline `<style>` + inlined data |
| `partners/nj-lab.html` (a near-identical duplicate, `partners/njlab.html`, is also live) | NJ State Lab — CCM partnership. 51 creators (CCM NJ Influencer Study), 6 sections, filterable grid, CSS vizzes. | 51 | Inline `<style>` + inlined data |
| `bluesky-creator-intelligence.html` | Bluesky Creator Intelligence — AT Protocol ecosystem map. 552+ creators (live from `assets/data/bluesky-creators.json`). Beat cluster map (live-computed), creator index, methodology band, coverage gaps + suggest-a-creator. Canonical URL: `/bluesky-creator-intelligence`. **Nav inclusion: flag for James — not added to header.js this session.** | 552+ (live JSON) | `variables.css` + inline `<style>` + `header.css` |

Pages should link `variables.css` first and avoid redefining canonical tokens inline. As of Oct 22, 2026 a few pages still carry an inline `:root` alias block, and some pages (`teamdmv`, `watershed-preview`, the nodes-and-networks preview) have their own palette; see `docs/design/v15-discovery/V15-DISCOVERY-REPORT.md` Track B.

### Internal / dev-only pages (not public-facing — skip OG tags, skip in bulk operations)

| File | Notes |
|------|-------|
| `what-we-do.html` | Legacy URL — redirects to `about-this-project.html` via `_redirects` |
| `about-this-project.html` | Canonical "About This Project" page (replaced what-we-do.html) |
| `_deprecated/postcard.html` | **Retired July 2026** — Starter Pack builder. No traffic, stale creator-count copy. `/postcard` now redirects to `/` via `_redirects` (the matching Cloudflare Pages Function that used to intercept `/postcard` was also removed — see `_deprecated/functions-postcard.js` — Functions take precedence over `_redirects`, so it had to go too). Its curate-and-share interaction pattern is a reference point for the planned creator profile card system (see Out of Scope below) — not currently active work. |
| `_deprecated/pack.html` | **Retired July 2026** — separate, older full creator-database + curate-and-share view (its own inline fetch of `creators-data.json`, own postcard-style share feature — unrelated to `main.js`'s `renderPackCanvas`, which is a distinct feature embedded directly in `search.html`). Never linked from live nav; its canonical `/pack` URL was already being shadowed by a stale `/pack → /postcard` redirect. `/pack` and `/pack.html` now redirect to `/`. |
| `atlas-portal/index.html` | Internal portal |
| `atlas-portal/google-form-template.html` | Internal template |
| `bluesky-creator-intelligence-v2/v3/v4/v5.html` | Version history — not public (superseded by current file) |
| `beat-tech.html`, `beat-climate.html`, `beat-finance.html` | Research pages — not public |
| `chicago-analysis.html`, `chicago-survey.html` | Internal research — not public |
| `atlas-signal-brief.html` | Internal brief — not public |
| `_deprecated/knight-brief.html` | **Retired July 2026** — internal Knight Foundation pitch brief. Not linked from anywhere live; `/knight-brief` and `/knight-brief.html` now redirect to `/`. |
| `partners/_shell.html` | Partner page template — not public |

### Logo files (assets/images/logos/)

| File | Use |
|------|-----|
| `Atlas_logo_lockup_horizontal_blk_web.svg` | Site header on a white header (default). Replaced `Journalism_Atlas_wordmark_horizontal_lockup_black.svg` (byte-identical artwork, left in the folder, now unreferenced) |
| `Atlas_logo_lockup_horizontal_wht_web.svg` | Not used in the site header (the black header is retired in v16.3); kept in the asset library for other uses; same geometry, `fill="#fff"` |
| `Journalism_Atlas_wordmark_horizontal_lockup_white.png` | Footer (black background) |
| `Journalism_Atlas_wordmark_stacked_green_white (3).png` | Hero section on search.html |
| `Journalism_Atlas_logo_acid_green.png` | Icon-only uses |

The `_lockup_` files (no "horizontal" in name) are the old equivalents — prefer the `_horizontal_lockup_` versions going forward.

---

## Out of Scope Until Further Notice

- Full postcard card system — pending James's spec (see `_deprecated/postcard.html` for the retired reference implementation's curate-and-share interaction pattern)
- Additional city lab pages beyond Chicago — same pattern as city-lab-chicago.html when ready
- Mainstream outlet layer in city-lab-chicago (Tracy Baim / Liz feedback — separate session)
- Additional ICFJ region labs (africa-lab, asia-lab, etc.) — same pattern as latin-america-lab.html
