# Atlas Design Tokens — v16.3
*Canonical design reference — committed to repo as source of truth for implementation*

*Last updated: November 30, 2026*
*Previous version: v16.2 (November 18, 2026)*
*Owner: James (james@journalismatlas.com)*

> **How this file works:** This is the single source of truth for all visual decisions. When Justin implements design changes with Claude Code, he references this document. If it's not here, it doesn't get implemented. If it changes here, it changes everywhere. **The values and rules in this file are locked** (see Governance, Locks and Exceptions): no session, brief or request can add, change or override them. Only a new token version, approved by James, can.

### What changed in v16.3
v16.3 replaces v16.2 in full. It's a point release that makes every page share one width, one header and one footer, settles the patterns Pulse v2 introduced, and adds an exception for named infographics. It adds no colors, typefaces, sizes or weights: every value in it already exists in v16.2. Everything not listed here carries over from v16.2 unchanged.

- **One layout container.** Every section's content sits in one container: 1440px maximum, with 48px (`2xl`) side padding at 768px and wider and 16px (`md`) below 768px. Backgrounds (bands, the header, the footer) always run edge to edge; only content is contained. The 1200px card grid is retired: card grids span the container. The 680px text column caps running text (intros, notes, captions) and starts at the container's left edge. Replaces v16.2's 16px inner padding at every width. See Spacing & Layout.
- **One layout breakpoint: 768px.** Side padding changes only there. Components may reflow at other widths, but margins don't.
- **One header and one footer on every public page.** Every public page loads the shared `header.js` and `footer.js` and never restyles them. The "Research from the Atlas" strip is part of the shared header. The only pages outside this rule are those in the Exceptions register. See Site Header and Site Footer.
- **The black header is retired.** The header is white on every page. `Atlas_logo_lockup_horizontal_wht_web.svg` stays in the asset library for other uses.
- **The phone menu lists exactly the desktop nav items.** Pages reachable only from the phone menu move to the footer.
- **Footer tagline text.** The footer line is "Independent journalism is moving. We're following it." (not the brand tagline), in the specified Small style. Changing its wording is a later decision, not part of this release.
- **Exceptions: co-branded or password-protected only.** A page keeps an exception only if it's a co-branded project listed by name and path in this file, or if it's password-protected when v16.3 deploys. Otherwise it follows every rule from that deploy onward, preview pages included. A co-branded project may use its own header, footer, typefaces and palette. See Exceptions.
- **Infographic exception (new).** Named infographics may break component state rules, stroke weights, shape sizes and opacities, and tints on graphic shapes. They never break the typefaces, the type floor, text contrast, keyboard access, the meaning of Acid Green or the meaning of Tier 4 colors. Each is registered by name and path. First entries: the Pulse beat field and the home page hero beat map. See Infographic Exception.
- **Pulse beat field states.** A hovered or selected cluster fills with `#121212`, its dots turn Acid Green, and its labels turn white with a `#121212` outline. A selected cluster stays lit while another is hovered. See Infographic Exception.
- **Cards on dark sections** are step 7 (`--color-surface-dark`) with a step-5 outline (`--color-border-on-dark`). White cards aren't used on dark sections.
- **No separate H4 style.** Headings below H3 use H3 (titles) or Label (sub-sections). See Type Scale.
- **Standalone action links are instruction links** (Source Code Pro caps ending in →) or buttons, never sentence-case links on their own.
- **Beat tags show no dot** until the category-color project (gated on Ryan's taxonomy mapping) ships. See Tags and Labels.
- **Share card interim treatment** until v17: the Pulse share card keeps its shipped sizes, with Source Code Pro at 500, no clipped text, and its preview shown on the page only where it renders at half size or larger. See Interim Treatments.
- **Enforcement:** eight new `check_brand.py` rules (font loading, the type scale, weight by family, Acid strokes on light surfaces, dark-surface classes, the container, the shared header and footer, and drift between `variables.css` and this file), and a stricter radius rule. See Enforcement.
- **Releases are complete packages.** Every token version ships as a package with a go/no-go outline for Justin and no open items. If Justin says no-go, the revision reuses the same version number. See Governance.

### What changed in v16.2
v16.2 replaced v16.1 in full. It was a point release that made italics available for the Atlas editorial style (ATLAS-EDITORIAL-STYLE-v1.md). No color, size, weight, spacing or radius changes.

- **Inter Italic 400, 600 and 700 join the font allowlist.** The italics match the three roman weights, so a title of a work can be italic in body text (400), an H3 (600) or an H1 or H2 (700). The shared `header.js` loads them for every page. See Italics.
- **Merriweather italic (400 and 700) is for inline italics in editorial article prose,** not only emphasis. This file says where italic styles are available; ATLAS-EDITORIAL-STYLE-v1.md says when to use them (titles of works, and other *Chicago* uses).
- **Source Code Pro stays upright.** It has no italic in the system. Labels and tags are never italic; a title inside a label or tag is set in plain type. A build check, `mono-italic`, fails on italic Source Code Pro.
- **No synthesized italics.** Browsers never slant a font that has no italic loaded (`font-synthesis: weight` on the root).
- **Co-branded reports may use the italics of their partner's approved typefaces.** Their copy follows the Atlas editorial style in full. See Exceptions.
- **Nodes and Networks is published.** Its exception names `nn/`, the source of the published report at /nodes-and-networks/. The partners are named as the published report names them: the Knight Center for the Future of News and the ASU Cronkite School.
- **Inter 500 stays loaded until the level-set** (Interim Treatments), so older text still set at 500 doesn't shift. It has no italic.
- **The Atlas editorial style joins the canonical files.** Copy rules for editorial output live in ATLAS-EDITORIAL-STYLE-v1.md; design values stay here. See Canonical Files.

### What changed in v16.1
v16.1 replaced v16 in full. It was a point release that settled the questions blocking the v16 level-set (James's decisions, November 3, 2026).

- **One error red: `#b3261e`.** It replaces `#f50000` everywhere, on every page, through `--color-error`. On light surfaces it may be text, icons, outlines or a fill; on dark surfaces it's a fill with white text only, never text, icons or thin lines (the same pattern as Acid Green on light surfaces). See Tier 5 and Error Red by Surface. The provisional error variables and `--color-error-dark` (`#ff4422`) are retired.
- **No dark mode, anywhere, for now.** No page may restyle itself for a viewer's dark-mode setting. Pulse's page-only dark mode is removed. A full site dark mode is a future design initiative, considered only after the site is consistent.
- **Acid and Lime tints allowed until v17.** Acid Green or Lime Green with transparency may be used as hover and overlay tints in backgrounds, borders and shadows, never as text, icons or thin strokes. This records what the site already does; it adds no new hex. See Tints.
- **Provisional rules are void.** A design rule that isn't in this file doesn't apply, wherever it's written. The provisional rules added on October 28 ("monospace = live or versioned data only", "Acid = changed recently", the provisional error roles) are withdrawn.
- **Interim treatments until v17** for things the tokens don't yet define (a "live" signal, warnings, a phone-size Display step, strokes on dark mastheads, tab strips). See Interim Treatments.
- **GitHub review is deferred.** Justin makes every change in the repo. James's code-owner review comes after the site is level-set; until then the build check is the lock. See Enforcement.

### What changed in v16
v16 replaced v15 in full. **It was a consolidation, not a redesign:** every color, size, weight, spacing value and radius was the v15 value. v16 locked those values, closed the gaps that let pages ship off-system, and added enforcement.

- **Governance, locks and exceptions (new section).** Justin makes product, structure, copy and build decisions. Design values are fixed by this file and change only through a new token version approved by James. Claude refuses requests that would break them.
- **Font allowlist.** Inter, Merriweather and Source Code Pro are the only typefaces on journalismatlas.com, plus Material Symbols Outlined for icons. Every other family is off-system, including system font stacks named on a page.
- **Typeface by role.** Every heading at every level is Inter, on every page. Merriweather is body prose inside editorial articles only, never headings, subheads, claims, ledes, numerals or pullquotes.
- **Monospace by role.** Source Code Pro is for all-caps labels and tags only. Sentence-case text that was set in a mono font becomes Inter Small; bold mono numerals become Inter 700 at a type-scale size.
- **The type floor applies everywhere.** No text below 12px anywhere: pages, inline styles, chart legends and labels, canvas and SVG text. 12px is Source Code Pro Tag only; all other text is 13px or larger.
- **Font tokens.** `--font-heading` and `--font-prose` added; `--font-editorial` and `--font-ui` retired. Pages set type only through `var(--font-*)`; only `variables.css` names a family.
- **Fonts load in one place.** The shared `header.js` loads Inter, Source Code Pro and Material Symbols for every page. Pages don't add font links, except editorial articles loading Merriweather.
- **Inter weights are 400, 600 and 700.** Inter 500 is off-system (weight 500 was already Source Code Pro only in v15).
- **One header, one footer.** Footer type is specified (see Site Footer). No page carries its own footer strip.
- **Text colors come from role variables.** Opacity-based text colors (e.g. `rgba(255,255,255,0.3)`) are off-system.
- **Exceptions register.** Co-branded reports (Nodes and Networks) and one internal Google Form mock-up sit outside the rules, by name. *(v16.3: exceptions are now limited to co-branded projects and password-protected pages.)*
- **Enforcement (new section).** `scripts/check_brand.py` runs in every build and fails on new violations; GitHub requires James's review for the files that hold the rules.
- **Canonical files (new section).** One location for every design document; outdated files are archived.

### Carried over from v15
v15's changes, all still in force:

- **The website moves from the Cool to the Neutral gray scale.** Every semantic gray role now points at a `--gray-neutral-*` variable. See Semantic Color Assignments.
- **Cool becomes the graphics scale:** infographics, charts, data visualizations and editorial illustrations. Decks, social and print may use either.
- **Embedded graphics count as their own surface,** so a Cool-scale chart may sit on a Neutral-scale page without breaking the one-scale-per-surface rule.
- **Off-system grays now snap to Neutral** by role, not Cool.
- **Disabled state** is `#909090` (Neutral step 4), was `#909097`.
- **No color coding by section or content type** is now written into this file.
- **Green means interaction.** Acid Green marks hover, press and selected states (and may be used for eyebrows on dark surfaces). The one-acid-moment-per-composition limit is dropped. Lime Green is the keyboard focus ring on dark surfaces only; it's no longer a hover color.
- **Buttons: two styles,** replacing v14's acid-at-rest primary CTA. Primary: step-6 fill, white text, outline; white when selected. Secondary (filters and repeated options): outline only, black text; black when selected. Both turn Acid Green on hover and press. See Component States.
- **Links:** instruction links are Source Code Pro caps with →, underlined on hover; body links stay underlined at rest; dark-surface link hover moves from Lime to Acid Green.
- **Tags:** fill or outline, never both; content type, status and beat category standardized. See Tags and Labels.
- **Typography:** weight 800 retired, Display drops to 700. Micro (11px Inter) is replaced by Label (13px) and Tag (12px), both Source Code Pro Medium caps. 12px Source Code Pro is allowed below the 13px floor for tags, badges and card meta lines (e.g. the Pulse card date · publication line).
- **Radius:** 6px for everything; pills (`9999px`) retired.
- **Migration:** repoint the semantic role variables from Cool to Neutral; see Migrating to the Neutral scale.
- **Owner contact** updated to james@journalismatlas.com.

### Carried over from v14
- **Site header: white is the default** (the live look); black when a page needs it. This reverses the earlier v13, which made black the default. *(v16.3: the black header is retired; white on every page.)*
- **Report "Jump to" sub-nav moves to white** to match the header, with Dark Olive hover and active states. See Site Header.
- **Inline text links:** Dark Olive, underlined, on light surfaces; white, underlined, on dark. New variables `--color-link` and `--color-link-on-dark`. *(v15: dark-surface hover is now Acid Green.)*
- **CSS variable migration:** add `--color-acid`, `--color-lime` and `--color-olive`, then migrate each use by role. `--color-accent` is not repointed in place.
- **Off-system grays:** any gray outside the two scales (including the warm-gray family) is off-system. *(v15: they now snap to Neutral.)*
- **Charts:** moving charts to `ATLAS_VIZ_COLORS` is a separate project, gated on Ryan's taxonomy mapping.
- **Logos:** web SVG folder added; the live header file `Journalism_Atlas_wordmark_horizontal_lockup_black.svg` is flagged for replacement.

### Carried over from v13
- **Greens by surface.** Acid Green is fill-only on light surfaces; never text, icons or thin strokes there (1.2:1 on white). *(v15: Lime Green is now the dark-surface focus ring only.)*
- **Dark Olive `#5d7400`** is the green for text, icons and thin strokes on light surfaces (5.3:1 on white).
- **Focus ring follows the surface:** Lime Green on dark, Dark Olive on light.
- **`#bdbdbd` mapping** clarified by role.
- **Tier 2 contrast figures** show both scales (Neutral / Cool).

*v12's changes (new monotone scales, five-tier structure, `#ffaa00`, black-or-white header, white header logo) are recorded in the decisions log.*

---

## Governance, Locks and Exceptions (v16)

### Who decides what

| Area | Decides | Notes |
|---|---|---|
| Product, structure, pages, priorities, copy, build and release | **Justin** (CEO) | Within the locked rules below |
| Design values and rules: color, type, size, weight, spacing, radius, layout width, iconography, component states | **Locked in this file** | Change only through a new token version written or approved by **James** (Creative Director) |
| Data categories, taxonomy and creator metadata | **Ryan** (COO) | Tier 4 color changes also need James's sign-off |

### How a token version is released (v16.3)
- **Every token version is a complete package:** this file, the brand guide (and the project instructions or editorial style, if they change), a developer brief for Claude Code, and a short outline for Justin.
- **No open items.** A package contains only settled decisions. Anything not settled stays under the existing rules and interim treatments; it's never left as a question inside a release.
- **Justin's choice is go or no-go.** On go, he deploys the package as written, with no further input from James. On no-go, James addresses his concerns and reissues the package under the **same version number**, because the rejected version was never deployed. Rejected files are archived as unadopted drafts.

### What's locked
Everything in this file. In practice, nobody, including Claude, picks a color, typeface, size or weight. Every one of them comes from a role in this file. Specifically:

- **Typefaces:** the font allowlist (Typography), including the styles (roman, italic) each family may use. No other family, including system stacks, on any page.
- **Colors:** the five tiers. No other hex, and no opacity-based text color.
- **Type scale, weights and the type floor.**
- **Spacing scale, radius, layout container, widths, icon set and sizes.**
- **The shared header and footer.**
- **Component states:** buttons, links, tags, eyebrows, nav.
- **Anything not defined here doesn't get built** until a token version defines it. Examples that are not defined today: a dark mode (site-wide or per page), a "live" status color, a warning color, page-local token sets. Until v17, Interim Treatments says what to use instead.
- **No provisional rules.** A rule written anywhere else (a rules file, a brief, a README, a code comment) that adds to or differs from this file doesn't apply. Rules files for Claude Code restate this file; they don't extend it.

### How Claude applies the locks
- Claude (in this project, in Claude Code and in any brief) implements only values and rules from this file and the brand guide.
- If a request, brief or reference design names a font, color, size or rule that isn't here, Claude doesn't translate it into the nearest token ("a display serif → our serif", "an orange accent → our accent"). It applies the token for each element's **role** (a headline is Inter at its Type Scale size), builds that, and lists what the request asked for that the tokens can't give.
- Claude doesn't edit this file, the brand guide, `variables.css`, `scripts/check_brand.py` or its baseline to make a request fit. Proposed changes go to James as a note for the next token version.
- These rules hold whoever asks, including Justin and James. James changes them by issuing a new version, not in a session.

### Exceptions (v16.3)
**Public means every rule.** Every page anyone can reach on journalismatlas.com follows every rule in this file, whether or not it's indexed or linked. Preview pages are public pages. There's no stage at which rules apply only "once a page is published."

**A page keeps an exception only if:**
1. it's a **co-branded project listed by name and path** in the table below, or
2. it's **password-protected when v16.3 deploys** (and stays protected).

Otherwise it follows every rule from the v16.3 deploy onward. A co-branded project may use its own header, footer, typefaces (including their italics) and palette. Its words follow ATLAS-EDITORIAL-STYLE-v1.md in full, and the Atlas pages around it (landing pages, cards and links to it) follow every rule. New co-branded projects are added only in a token version.

| Exception | Paths | What's allowed | Why |
|---|---|---|---|
| **Co-branded project: Nodes and Networks** (with the Knight Center for the Future of News and the ASU Cronkite School) | `nn/` (the published report, served at /nodes-and-networks/), `preview/nodes-and-networks-*`, `preview/nn-launch-kit/`, `assets/nn5/`, `nodes-networks-v5/`, `tools/preview-build/` | Its own header and footer; the report's own type (Inter Tight, Source Serif 4; DM Sans and Libre Baskerville in the earlier preview), including their italics, and palette | Co-branded publication with its own design |
| **Internal Google Form mock-up** | `atlas-portal/google-form-template.html` | Roboto | Mirrors Google Forms on purpose. **Keeps this exception only if password-protected when v16.3 deploys;** otherwise it follows every rule |

**Infographics** have their own, narrower exception (see Infographic Exception). It covers how a named graphic behaves, not the page around it.

**Project C** is a separate brand: Atlas tokens don't apply. Check projectc.biz/style-guide before flagging its choices.

---

## Color Palette

**Brand colors express; data colors encode.** Every color belongs to exactly one tier, and each tier has one job.

| Tier | Job | Where it's used |
|---|---|---|
| 1. Core brand | Identity | Hover, press and selected states; focus ring; brand marks |
| 2. Monotones | Structure | UI, text, surfaces, borders |
| 3. Brand secondary | Expression | Decks, social, Pulse and editorial graphics, campaigns, print |
| 4. Data categories | Encoding | Anything that represents a taxonomy category: charts, category tags, labels |
| 5. System | Feedback | Errors, focus, display accent on dark surfaces |

**Rules across tiers**
- Don't mix brand secondary and data-category colors in one composition.
- Shared hexes are allowed only when deliberate and documented here. Avoid near-duplicates.
- New data categories draw from the brand secondary palette first, where contrast allows.
- Editorial annotations (e.g. a "HIRED" badge) use monotones. System feedback uses Tier 5. Never conflate the two.

### Tier 1 — Core Brand

| Name | Hex | sRGB | Use |
|------|-----|------|-----|
| Acid Green | `#ceff00` | 206, 255, 0 | **Interaction (v15):** hover, press and selected states. Also eyebrow labels on dark surfaces. No per-composition limit. Never a success/go signal |
| Lime Green | `#97d600` | 151, 214, 0 | **In UI, the keyboard focus ring on dark surfaces only (v15).** No longer a hover color. Otherwise brand materials |
| Dark Olive | `#5d7400` | 93, 116, 0 | **In UI:** the green for text, icons, underlines and thin strokes on light surfaces — hover and selected text, the current nav item, body links, focus ring. Never a fill or button background, and never resting decoration (for example, a numeral or label at rest). Otherwise design elements (decks, print, graphics) |

### Greens by Surface

| | On dark surfaces (step 6–8) | On light surfaces (step 1–2) |
|---|---|---|
| **Acid Green `#ceff00`** | Hover, press and selected: fills, text, underlines, icons. Eyebrow labels (17.9:1 on black) | **Fill only** (button hover and press), with black text on top (17.9:1). Never text, icons or thin strokes (1.2:1 on white) |
| **Lime Green `#97d600`** | Keyboard focus ring only (11.9:1 on black) | Not used |
| **Dark Olive `#5d7400`** | Not used in UI (4.0:1 on black — use Acid Green) | Text, icons and underlines for hover and selected states; body links; focus ring (5.3:1 on white, 4.6:1 on Neutral step 2 `#efefef`) |

Links, buttons and nav are specified in Component States.

### Tier 2 — Monotones

Two 8-step scales with matched contrast, each with a job (v15):

- **Neutral — the website scale.** Every semantic gray role on the site.
- **Cool — the graphics scale.** Infographics, charts, data visualizations and editorial illustrations.
- **Decks, social and print** may use either scale.

**Use one scale consistently within a surface** — don't mix neutral and cool steps on the same page. An embedded graphic (chart, infographic, illustration) counts as its own surface: a Cool-scale graphic may sit on a Neutral page, but the page chrome around it stays Neutral.

| Step | Neutral | Cool | Contrast on white (Neutral / Cool) | Use |
|---|---|---|---|---|
| 1 | `#FFFFFF` | `#FFFFFF` | — | Card backgrounds, reversed text, the header |
| 2 | `#EFEFEF` | `#EFEFF4` | — | Page backgrounds, secondary surfaces |
| 3 | `#C6C6C6` | `#C6C6CD` | 1.7 / 1.7:1 | Borders/dividers on light surfaces; secondary text on dark surfaces (12.3 / 12.4:1 on black) |
| 4 | `#909090` | `#909097` | 3.2 / 3.2:1 | **Large text, UI elements and presentation backgrounds only** — never body or small text on white; muted/disabled |
| 5 | `#5E5E5E` | `#5E5E64` | 6.5 / 6.4:1 | Secondary text on light surfaces — the lightest step safe for body text on white |
| 6 | `#303030` | `#303036` | 13.2 / 13.1:1 | Primary text, UI workhorse |
| 7 | `#121212` | `#121218` | — | Dark surfaces, cards on dark sections |
| 8 | `#000000` | `#000000` | 21:1 | Headings, the footer, strongest contrast |

```css
:root {
  /* Neutral scale */
  --gray-neutral-1: #ffffff;
  --gray-neutral-2: #efefef;
  --gray-neutral-3: #c6c6c6;
  --gray-neutral-4: #909090;
  --gray-neutral-5: #5e5e5e;
  --gray-neutral-6: #303030;
  --gray-neutral-7: #121212;
  --gray-neutral-8: #000000;

  /* Cool scale */
  --gray-cool-1: #ffffff;
  --gray-cool-2: #efeff4;
  --gray-cool-3: #c6c6cd;
  --gray-cool-4: #909097;
  --gray-cool-5: #5e5e64;
  --gray-cool-6: #303036;
  --gray-cool-7: #121218;
  --gray-cool-8: #000000;
}
```

**Site scale (v15):** the website uses the **Neutral** scale for its semantic roles (below). The **Cool** scale stays on-system for graphics (see above).

### Tier 3 — Brand Secondary

Expression only. Carries no meaning. **Never used for UI states or data categories.**

| | Top row | Bottom row |
|---|---|---|
| Yellow | `#fff700` | `#806600` |
| Orange | `#ffaa00` — Atlas brand orange | `#b35100` |
| Pink | `#ff66ff` | `#a100a1` |
| Magenta | `#ff33cc` | `#a1006c` |
| Cyan / Blue | `#00e5ff` | `#005ea3` |

- `#ffaa00` (sRGB 255, 170, 0; CMYK 0, 33, 100, 0) **replaces `#ff9600` everywhere**, including any D3 or chart code.
- The top row is bright: `#ffaa00` is 1.9:1 on white, so top-row colors never carry text on white. On black they're strong (`#ffaa00` 11:1).
- Full sRGB and CMYK values: Atlas-Style_Guide_October_2026_v1.pdf.
- **Known interim state:** some charts use brand secondary colors as category colors until the category-color project ships (see D3 Visualization Color Array). This is the only place Tier 3 may stand for a category, and only inside a chart or a registered infographic, never in UI text or tags.

### Tier 4 — Data Categories

See the D3 Visualization Color Array below. **These colors mean their category wherever they appear**, not only in D3 charts.

### Tier 5 — System

| Role | Value | Notes |
|---|---|---|
| Error state | `#b3261e` | Validation, destructive actions, failed states. v16.1: replaces `#f50000`. See Error Red by Surface |
| On-error (text on error) | `#ffffff` | 6.5:1 on `#b3261e` |
| Focus ring (dark surfaces) | `2px solid #97d600`, offset `2px` | Keyboard navigation |
| Focus ring (light surfaces) | `2px solid #5d7400`, offset `2px` | Lime fails 3:1 on light surfaces (v13) |
| Dark-surface display accent | `#ffbc00` | Display use on dark surfaces (e.g. a large stat). Despite the old name, not a dark-mode color |

Never decorative, never a category.

### Error Red by Surface (v16.1)

One error red, `#b3261e`, used two ways. It mirrors Greens by Surface: a color that's too dark to read on dark surfaces works there only as a fill.

| | On light surfaces (step 1–2) | On dark surfaces (step 6–8) |
|---|---|---|
| **Error `#b3261e`** | Text, icons, outlines and fills. 6.5:1 on white, 5.7:1 on `#efefef` | **Fill only**, with `#ffffff` text on top (6.5:1), e.g. an error banner or label. Never text, icons or thin lines (2.9:1 on `#121212`) |

- Error text on light surfaces starts with "Error:" or sits beside an error icon, so the error isn't carried by color alone.
- `#b3261e` is reserved for errors. It's distinct from the data-category reds (Criminal Justice `#e53935`) and the brand dark orange (`#b35100`), and it's never used for a category, a decoration or emphasis.
- `--color-error-dark` (`#ff4422`) and the four `--color-*-provisional` error variables are retired.

### Semantic Color Assignments

All gray roles reference the Neutral scale. "Replaces" lists the v14 Cool value, then the pre-v14 value.

| Role | Token | Hex | Replaces | Notes |
|------|-------|-----|----------|-------|
| Primary background | `--gray-neutral-2` | `#efefef` | `#efeff4`; `#efeff2` | |
| Card background | `--gray-neutral-1` | `#ffffff` | `#ffffff` | Cards on light surfaces |
| Dark surface | `--gray-neutral-7` | `#121212` | `#121218` | Dark sections, and panels, inputs and cards on dark sections |
| Primary text | `--gray-neutral-6` | `#303030` | `#303036`; `#313131` | 13.2:1 on white, 11.5:1 on page background |
| Heading text | `--gray-neutral-8` | `#000000` | `#000000` | |
| Secondary text (light surfaces) | `--gray-neutral-5` | `#5e5e5e` | `#5e5e64`; `#6b6b6b` | 6.5:1 on white, 5.6:1 on page background |
| Secondary text (dark surfaces) | `--gray-neutral-3` | `#c6c6c6` | `#c6c6cd`; `#bdbdbd`, `#a8a8a8` | 12.3:1 on black, 11.0:1 on step 7; covers small all-caps labels |
| Muted / disabled | `--gray-neutral-4` | `#909090` | `#909097`; `#9e9e9e` | Disabled UI is exempt from WCAG contrast; never use for readable small text |
| Border / divider (light surfaces) | `--gray-neutral-3` | `#c6c6c6` | `#c6c6cd`; `#bdbdbd` | Includes the header's bottom border |
| Border / divider (dark surfaces) | `--gray-neutral-5` | `#5e5e5e` | `#5e5e64`; `#bdbdbd` | Card outlines on dark sections. Footer dividers keep their existing low-opacity treatment per footer-redesign-spec.md |
| Interaction (hover, press, selected) | `--color-accent` | `#ceff00` | `#97d600` (hover, v14) | Acid Green — never a success/go signal. Fill only on light surfaces |
| Interaction text on light (text, icons, underlines) | `--color-accent-on-light` | `#5d7400` | | Dark Olive — see Greens by Surface |
| Primary button | `--color-button` | `#303030` | `#ceff00` at rest (v14) | Step 6; white text; outline `--color-button-outline` (step 5 on light) or `--color-button-outline-on-dark` (step 4 on dark) |
| Secondary button outline | `--color-button-2-outline` | `#303030` | | No fill; `#000000` text on light. On dark: `#ffffff` text, outline `--color-button-outline-on-dark` |
| Focus ring (dark surfaces) | `--color-focus` | `#97d600` | | Lime Green — its only UI role |
| Error state | `--color-error` | `#b3261e` | `#f50000` | v16.1. On dark surfaces: fill only, with `--color-on-error` text |
| On-error | `--color-on-error` | `#ffffff` | | Text on an error fill |
| Site header background | `--gray-neutral-1` | `#ffffff` | "white or black" (v14–v16.2) | v16.3: white on every page. See Site Header |
| Body link (light surfaces) | `--color-link` | `#5d7400` | | Underlined at rest; hover step 8 |
| Body link (dark surfaces) | `--color-link-on-dark` | `#ffffff` | | Underlined at rest; hover `#ceff00` (was `#97d600`) |
| Instruction link (light / dark) | `--color-text` / `#ffffff` | `#303030` / `#ffffff` | | Hover: `#5d7400` / `#ceff00`, underlined |

```css
:root {
  --color-bg:              var(--gray-neutral-2);
  --color-surface:         var(--gray-neutral-1);
  --color-surface-dark:    var(--gray-neutral-7);
  --color-text:            var(--gray-neutral-6);
  --color-heading:         var(--gray-neutral-8);
  --color-text-secondary:  var(--gray-neutral-5);
  --color-text-on-dark-2:  var(--gray-neutral-3);
  --color-muted:           var(--gray-neutral-4);
  --color-border:          var(--gray-neutral-3);
  --color-border-on-dark:  var(--gray-neutral-5);

  --color-accent:          #ceff00;  /* hover, press, selected; fill-only on light surfaces */
  --color-hover:           #ceff00;  /* v15: was #97d600; kept as an alias of --color-accent */
  --color-accent-on-light: #5d7400;  /* text, icons, underlines on light surfaces */
  --color-button:          var(--gray-neutral-6);
  --color-button-outline:  var(--gray-neutral-5);   /* light surfaces */
  --color-button-outline-on-dark: var(--gray-neutral-4);
  --color-button-2-outline: var(--gray-neutral-6);  /* secondary button on light */
  --color-focus:           #97d600;  /* dark surfaces; Lime's only UI role */
  --color-focus-on-light:  #5d7400;  /* light surfaces */
  --color-link:            #5d7400;  /* light surfaces, underlined */
  --color-link-on-dark:    #ffffff;  /* dark surfaces, underlined */
  --color-error:           #b3261e;  /* v16.1. Light surfaces: text, icons, outlines, fills. Dark surfaces: fill only */
  --color-on-error:        #ffffff;  /* text on an error fill */
  --color-display-dark:    #ffbc00;  /* dark-surface display accent (not a dark-mode color) */

  /* v16.3: focus-ring shorthands, matching Tier 5 */
  --focus-ring-light:      2px solid #5d7400;
  --focus-ring-dark:       2px solid #97d600;
}
```

**Mapping `#bdbdbd` (used for two roles in v11).** Decide by what the color is doing, not by its value:
- **Text** (a `color` property) on a dark surface → step 3, `--color-text-on-dark-2`.
- **Border** on a light surface → step 3, `--color-border`.
- **Border** on a dark surface → step 5, `--color-border-on-dark`.
- **Footer dividers** keep their existing low-opacity treatment.
- `#a8a8a8` (minimum secondary text) → step 3 on dark, step 5 on light.

**Migrating color variables.** The live site used `--color-accent` for Lime Green; this file defines it as Acid Green. Don't repoint an existing name in place. Instead:
1. Add explicit color names: `--color-acid: #ceff00; --color-lime: #97d600; --color-olive: #5d7400;`
2. Point each role variable above at them (e.g. `--color-accent: var(--color-acid);`).
3. Migrate each existing use by what it does: button at rest → `--color-button` with its outline; hover, press or selected fill → `--color-accent`; green text, icons or strokes on light → `--color-accent-on-light`; body links → `--color-link`. No green should remain on anything at rest except body links on light surfaces and eyebrows on dark.

**Migrating to the Neutral scale (v15).** Because every role already goes through a semantic variable, the switch is one change: repoint the role variables from `--gray-cool-*` to the matching `--gray-neutral-*` step (as in the block above). Then:
1. Search site CSS, templates and inline styles for the seven Cool hexes (`#efeff4`, `#c6c6cd`, `#909097`, `#5e5e64`, `#303036`, `#121218`, plus `#efeff2`) and replace each with its role variable.
2. Leave Cool hexes inside chart, infographic and illustration code. Those are graphics surfaces.
3. Keep both scale definitions in `:root`; Cool stays on-system for graphics.

**Off-system grays.** Only the values in the two scales are on-system. Any other gray in the codebase (e.g. `#d4d4d8`, `#b0b0b8`, `#888`, `#999`, `#aaa`, `#666`, `#555`, `#ddd`, `#eee`, `#1a1a1a`, `#0a0a0a`, and the warm family `#888880`, `#4a4a46`, `#ddddd8`) is off-system. Snap each to the **Neutral** scale by role: text on light → step 5 or 6; text on dark → step 3; borders on light → step 3; borders on dark → step 5; near-black surfaces → step 7; near-white surfaces → step 1 or 2.

**Text colors (v16).** Every text color is a role variable (or a hex from this file where a component spec gives one). Opacity-based text colors such as `rgba(255,255,255,0.3)` are off-system: they make contrast depend on the surface behind them, and most fail 4.5:1. On dark surfaces, secondary text is `--color-text-on-dark-2` (step 3); muted or disabled is step 4 or 5 per Component States. Low-opacity treatments stay allowed for dividers and decorative strokes (e.g. footer dividers per footer-redesign-spec.md), never for text.

**Tints (v16.1, until v17).** Acid Green (`#ceff00`) and Lime Green (`#97d600`) with transparency, written as `rgba()` or an 8-digit hex, may be used as hover and overlay tints in `background`, `border-color`, `box-shadow` and `outline`, and as the fill of non-text graphic shapes. Never as text, icons or thin strokes, and never as a resting state that signals meaning. v17 decides whether tints get named roles.

**Implementation note:** search the codebase for the six retired grays (`#313131`, `#efeff2`, `#6b6b6b`, `#9e9e9e`, `#bdbdbd`, `#a8a8a8`) and `#ff9600`. None should remain outside this file's history. Cool hexes should remain only in graphics code.

### Section and content-type color (v15)

The Atlas has no per-section color coding. Pulse, For Brands, Research & Writing and Partners all use the same system. A section's identity comes from typography and content, not from a color of its own. Content types (Essay, Field Study, Field Report, Report, Lab Note, Talk, Elsewhere) are told apart by their labels, not by color.

### Tags and Labels (v15)

**Fill or outline, never both.** Tags aren't clickable and have no hover. All tags: Source Code Pro 500, 12px, all caps, letter-spacing 0.08em, line height 1.2, padding `4px 8px` (`3px 7px` when outlined, so heights match), radius 6px.

| Tag type | Examples | Light surfaces | Dark surfaces |
|---|---|---|---|
| Content type | ESSAY, FIELD STUDY, REPORT, NEWSLETTER, WEBSITE | `#000000` text on `--gray-neutral-3` `#c6c6c6` fill (12.3:1) | Same |
| Status: confirmed | CHECKED TODAY, HIRED | `#ffffff` text on `#000000` fill | `#000000` text on `#ffffff` fill |
| Status: in progress | BEING TESTED | `#303030` text, `1px solid #303030` | `#ffffff` text, `1px solid #ffffff` |
| Status: excluded | KEPT SEPARATE | `#303030` text, `1px dashed #303030` | `#ffffff` text, `1px dashed #ffffff` |
| Beat category | TECHNOLOGY, HEALTH | 8px circle in the category's `ATLAS_VIZ_COLORS` hex, 6px gap, `#303030` text, `1px solid #c6c6c6` | Same dot, `#ffffff` text, `1px solid #5e5e5e` |

- **Platforms count as content types** (v16.3): NEWSLETTER, VIDEO, PODCAST and WEBSITE use the content-type tag.
- **Beat tags show no dot until the category-color project ships** (v16.3). `ATLAS_VIZ_COLORS` isn't in live code yet, and the site's beat names don't all map to a confirmed category. Until Ryan's mapping is done, a beat tag is the outlined tag above without the dot. The dot returns, for confirmed categories only, when that project ships.
- Beat tags carry their color on the dot, not as a fill, because several Tier 4 colors fail 4.5:1 with black or white text. Content-type and status tags never use Tier 3 or Tier 4 colors, never Acid Green, and never Dark Olive as a fill.
- **A tag is never a pill and never a full-width bar.** It's as wide as its text plus padding.

### Eyebrows (v15)

Source Code Pro 500, 13px, all caps, letter-spacing 0.12em. No arrow, not clickable, **no box, fill or outline** (v16.3: an eyebrow is never a pill or tag). `--color-text-secondary` (step 5) on light surfaces; `--color-text-on-dark-2` (step 3) or `#ceff00` on dark surfaces. The → arrow is what separates an instruction link from an eyebrow.

### Site Header (v16.3)

- **One header on every public page:** the shared header rendered by `header.js`, always white (`#ffffff`), logo `Atlas_logo_lockup_horizontal_blk_web.svg`. Pages never restyle it, add to it or replace it. The only pages without it are those in the Exceptions register.
- **The black header is retired** (v16.3). `header.js` has one theme; `data-header-theme` is removed. `Atlas_logo_lockup_horizontal_wht_web.svg` stays in the asset library for dark materials.
- **The header content sits in the layout container** (see Spacing & Layout), so its left and right edges line up with every section on the page. Its background runs edge to edge.
- **Header border:** 1px, `--color-border` (step 3).
- **Nav text:** step 6 at rest. Nav states: see Component States → Nav (v15). Selected: Dark Olive with a 2px underline.
- **Phone menu (v16.3):** lists exactly the items in the desktop nav, in the same order. Pages that only the phone menu linked to move to the footer. Menu heading ("Menu") in `--color-heading`; menu items Inter 600, 16px, `--color-heading`; hover and press per Nav.
- **"Research from the Atlas" strip:** part of the shared header. It looks and behaves the same on every page where it shows, and its content sits in the layout container.
- **Report "Jump to" sub-nav (long-form template):** matches the header and follows the Nav states: white background, step-3 bottom border, items in step 6; hover → Dark Olive, underlined; selected → Dark Olive with a 2px underline. This supersedes the black sub-nav in `Atlas-Long-Form-Report-Template-2026-09.md`.
- Anything docked to the header (e.g. the long-form report "Jump to" sub-nav) uses the same background as the header.

### Site Footer (v16, updated v16.3)

- **One footer on every public page:** the shared footer rendered by `footer.js`, logo `Atlas_logo_lockup_stacked_wht_web.svg`, layout per `footer-redesign-spec.md`, content in the layout container, background `#000000` edge to edge. No page adds its own footer, strip or "Powered by" line, or restyles the footer. The only pages without it are those in the Exceptions register.
- Footer type (all on the dark footer surface):

| Element | Style | Color |
|---|---|---|
| Column titles | Label: Source Code Pro 500, 13px, all caps, 0.12em, line height 1.4 | `--color-text-on-dark-2` (step 3) |
| Column links | Inter 400, 13px (Small), line height 1.5 | `#ffffff`; hover Acid Green, underlined |
| Footer line | Inter 400, 13px (Small), sentence case: "Independent journalism is moving. We're following it." (v16.3; changing its wording is a later decision) | `--color-text-on-dark-2` |
| Copyright line | Tag: Source Code Pro 500, 12px, all caps, 0.08em: "© 2026 TIJA LLC" | `--color-text-on-dark-2` |
| Legal links | Tag: Source Code Pro 500, 12px, all caps, 0.08em | `#ffffff`; hover Acid Green, underlined |

- Touch targets: footer links are at least 44px tall on touch devices (padding, not larger type).

### Infographic Exception (v16.3)

Some graphics need behavior the general component rules don't give, such as a cluster that fills when it's hovered. A **registered infographic** may break some rules, inside the graphic only.

**May break:** component state rules (hover, selected, focus treatment inside the graphic), stroke weights, the size and opacity of graphic shapes, and tints on graphic shapes, using colors from the five tiers.

**Never breaks:**
- the font allowlist and weights;
- the type floor (no text below 12px; 12px is Source Code Pro Tag only);
- text contrast (4.5:1, or 3:1 for large text), including labels over shapes;
- a visible keyboard focus ring, and keyboard access to anything interactive;
- the meaning of Acid Green (interaction only);
- the meaning of Tier 4 colors (each means its category);
- colors outside the five tiers.

**Registered by name.** A graphic gets the exception only by an entry in this table, with its paths. Calling something an infographic doesn't give it the exception. The page around a registered infographic follows every rule.

| Infographic | Paths | What it may break | Specification |
|---|---|---|---|
| **Pulse beat field** | The Pulse page's `#field` SVG and its panel script | State treatment; stroke weights (1px at rest; 1.5px, 2.5px and 3px in states); dot fill opacity (50% at rest) | See below |
| **Home hero beat map** | The home page hero visualization and its beat filter buttons | Shape sizes and opacities; stroke weights; uses brand secondary colors for beats (the known interim state, until the category-color project ships) | Labels and legends follow the type floor and allowlist; beat filter buttons are secondary buttons on dark (Component States) |

**Pulse beat field.**

| State | Cluster outline | Cluster fill | Dots | Labels (beat name and count) |
|---|---|---|---|---|
| Rest | 1px `--color-border` | None | `--color-text-secondary`, 50% opacity | `--color-text`, with a 4px `--color-bg` outline (`paint-order: stroke`) |
| Hover **and** selected (identical) | `--color-surface-dark` | `--color-surface-dark` (`#121212`) | `--color-acid` (`#ceff00`), 100% | `#ffffff`, with a 4px `--color-surface-dark` outline |
| Keyboard focus | 3px `--color-focus-on-light` (`#5d7400`) ring outside the cluster, on the light page | As its current state | As its current state | As its current state |

- **Hover and selected look the same.** A click or tap selects a cluster and opens its panel; the only visible difference is the panel's content. `aria-pressed="true"` marks the selected cluster for assistive technology.
- **A selected cluster stays lit while another is hovered.** Both show the lit state; the panel keeps showing the selected cluster.
- On touch devices there's no hover: a tap selects.
- Contrast: Acid Green on `#121212` is about 16:1; white on `#121212` is 18.7:1.

### Interim Treatments (v16.1, until v17)

These cover things the tokens don't define yet. Each uses only existing values. v17 may replace them.

| Need | Interim treatment |
|---|---|
| A "live" or "now" signal (e.g. For Brands' live dot) | Monotone: a `#ffffff` dot on dark surfaces, step 6 on light. Never Acid Green, which means interaction |
| Connecting lines and strokes in graphics on dark surfaces | Cool step 3 `#c6c6cd` (graphic surface) |
| A warning or "stale" state, a downward trend | `--color-text-secondary` (light) or `--color-text-on-dark-2` (dark), with the meaning in words or a glyph ("▼ 12%", "Updated 6 days ago"). Never carried by color |
| Display headings on phones | 48px at every width (no responsive step). The same holds for every type level: no level changes size by screen width |
| Tab strips (a row of view switches) | Secondary buttons, per Component States, with `aria-pressed` or `aria-selected` as the Selected state |
| A viewer's dark-mode setting | Ignored: pages render the same for everyone. No `prefers-color-scheme` styles, no `color-scheme: dark`, no theme toggle |
| Older text still set at Inter 500 (v16.2) | `header.js` keeps loading Inter 500, roman only, so those pages don't shift to 400. Inter 500 stays off-system: no new use, and no italic 500. The load is dropped once the level-set has mapped every remaining use to 400 or 600 |
| **Pulse share card** (v16.3) — a 1080×1080px image for Bluesky and LinkedIn | Kept as shipped: black (`#000000`) canvas, 84px padding; Inter 700 at 96px for the headline, Inter 400 at 38px (quote) and 34px (evidence line); Source Code Pro **500** at 26px (eyebrow, Acid Green) and 24px (byline and footer, step 3); a 6px Acid Green bar beside the quote. No text may be clipped: if the content doesn't fit, the evidence line is dropped for that card. Credit line: "The Independent Journalism Atlas". **On the page,** the scaled preview shows only where it renders at half size or larger (frame at least 540px wide); below that, the card's text appears as ordinary page content |

---

## D3 Visualization Color Array (Tier 4 — Data Categories)

*Used in: sunburst/wheel, bubble chart, treemap, all future data visualizations — and any non-chart element that represents a category (tags, labels).*
*Locked May 2026. Probable additions pending Ryan taxonomy confirmation before activation.*

```javascript
const ATLAS_VIZ_COLORS = {

  // CONFIRMED CATEGORIES (9)
  // These map to Ryan's current taxonomy. Do not reassign without James sign-off.

  "Politics & Government":  "#78909c",  // warm slate — intentionally non-partisan, avoids red/blue
  "Local News":             "#ff7043",  // vivid orange-red
  "Technology":             "#ba55cc",  // medium purple-magenta
  "Business & Finance":     "#c6a700",  // deep gold
  "Culture & Arts":         "#ef0e61",  // hot pink, slightly desaturated
  "Sports":                 "#2196f3",  // bold blue
  "Health":                 "#00acc1",  // cyan-teal
  "Environment":            "#26a69a",  // teal-green — distinct from brand greens
  "International":          "#d81b72",  // deep rose-pink

  // PROBABLE ADDITIONS (6)
  // Pre-assigned pending Ryan confirming taxonomy. Do not activate until
  // Ryan validates the category name and slug. Names below are working titles.

  "Criminal Justice":       "#e53935",  // strong red
  "Immigration":            "#7c4dff",  // electric violet
  "Science":                "#5b7fa6",  // denim blue-gray
  "Housing":                "#bf5a3a",  // terra cotta
  "Religion / Faith":       "#a1887f",  // warm taupe
  "Labor / Economy":        "#6a8d9b",  // cool blue-gray

  // RESERVE SLOTS (3)
  // Unassigned. Available for new categories Ryan adds.
  // ⚠ Too light on white and near-duplicates of brand secondary colors.
  //   Before activating: darken, and either adopt the matching brand secondary
  //   hex or move clearly away from it. Requires James sign-off.

  "Reserve A":              "#ea80fc",  // light magenta — near #ff66ff
  "Reserve B":              "#40c4ff",  // light cyan — near #00e5ff
  "Reserve C":              "#ffab40",  // light amber — near #ffaa00

};

// Flat array (for D3 contexts requiring ordered list rather than named map)
const ATLAS_VIZ_COLORS_ARRAY = [
  "#78909c",  // Politics & Government
  "#ff7043",  // Local News
  "#ba55cc",  // Technology
  "#c6a700",  // Business & Finance
  "#ef0e61",  // Culture & Arts
  "#2196f3",  // Sports
  "#00acc1",  // Health
  "#26a69a",  // Environment
  "#d81b72",  // International
  "#e53935",  // Criminal Justice
  "#7c4dff",  // Immigration
  "#5b7fa6",  // Science
  "#bf5a3a",  // Housing
  "#a1887f",  // Religion / Faith
  "#6a8d9b",  // Labor / Economy
];
```

**Implementation status (Nov 2026):** none of these values are in live code yet. Charts currently use brand secondary colors as category colors, a known interim state. Moving them to this array is a separate project, gated on Ryan's taxonomy mapping. Until it ships, beat tags show no dot (see Tags and Labels).

**Color assignment rules:**
- Acid green `#ceff00` is excluded — reserved for interaction states (v15)
- Error red is excluded — reserved for system feedback only
- Brand secondary colors (Tier 3) never appear in the same composition as category colors
- All confirmed colors pass contrast on both white and black backgrounds
- Luminosity target: ~50–65% HSL lightness across the confirmed set

---

## Typography

*v15: weight 800 retired; Micro replaced by Label and Tag in Source Code Pro. v16: font allowlist, typeface by role, monospace by role, type floor everywhere, font tokens. v16.2: Inter Italic; italics by role. v16.3: no separate H4 style; no size changes by screen width.*

### Font Allowlist (v16)

These are the only typefaces on journalismatlas.com and in Atlas materials. Anything else is off-system, wherever it appears: a page, a stylesheet, an inline style, a script, a chart, a canvas.

| Family | Weights | Role |
|---|---|---|
| **Inter** | 400, 600, 700; italic 400, 600, 700 (v16.2) | Everything except the two roles below |
| **Source Code Pro** | 500 only, upright only (no italic) | All-caps labels and tags |
| **Merriweather** | 400; italic 400 and 700 for inline italics in prose (v16.2) | Body prose inside editorial articles only |
| **Material Symbols Outlined** | Icon font | Icons only (see Iconography) |

**Off-system, by name (not a complete list; the allowlist is what counts):** Hanken Grotesk, DM Mono, JetBrains Mono, DM Sans, Playfair Display, Space Mono, Libre Baskerville, Inter Tight, Source Serif 4, Roboto, Georgia, Arial, Helvetica Neue, and system stacks (`-apple-system`, `BlinkMacSystemFont`, `system-ui`, `Segoe UI`) named on a page. Metric fallbacks for the three fonts are defined once, in `variables.css` (see Font Tokens). The only exceptions are in the Exceptions register.

### Font Stack

| Role | Family | Notes |
|------|--------|-------|
| Primary / UI | **Inter** | Google Fonts. Used everywhere: site, decks, Google Docs. Variable font (wght 100–900); the brand uses 400/600/700, roman and italic (v16.2). Hanken Grotesk is retired from the brand entirely. |
| Monospace | Source Code Pro | Google Fonts. Weight 500 only, upright only. All-caps UI labels: eyebrows, tags, instruction links, footer and nav labels, card meta lines. 13px floor, except 12px tags, badges and card meta lines. |
| Secondary serif | **Merriweather** | Google Fonts. Body prose in editorial articles only (see Typeface by Role). Never headings or display text. |
| Icons | Material Symbols Outlined | Google Fonts. See Iconography. |

### Typeface by Role (v16)

| Element | Typeface |
|---|---|
| Display, H1, H2, H3, and any heading element below H3, on every page including editorial articles | **Inter** (`--font-heading`) |
| Section claims, ledes, decks, subheads, framing lines, intros | **Inter** |
| Stat numerals, pullquotes, captions, figure titles, table text | **Inter** |
| Buttons, forms, nav, cards, body copy on non-article pages | **Inter** (`--font-primary`) |
| All-caps labels: eyebrows, instruction links, tags, badges, card meta lines, footer labels | **Source Code Pro 500** (`--font-mono`) |
| Running body prose (`p`, `li`, blockquote text) inside an **editorial article** | **Merriweather** (`--font-prose`) |

**Editorial articles** are essays and long-form reports published as articles: `watershed/` today, and pages built from the long-form report template. Landing pages, product pages, Pulse, For Brands, partner pages, City Labs and the database are never editorial articles, however editorial their tone. Watershed is the reference: Merriweather prose; Inter for its headings, pullquotes, figures and captions.

### Monospace by Role (v16)

Source Code Pro is for **all-caps labels and tags**. When converting older mono text (DM Mono, JetBrains Mono, or Source Code Pro used outside its role):

| What the text is | Becomes |
|---|---|
| All-caps eyebrow, section label, instruction link, filter or sort label, graphic heading | **Label:** Source Code Pro 500, 13px, caps, 0.08–0.12em |
| All-caps tag, badge, chip, status, count label, card meta line, graphic legend | **Tag:** Source Code Pro 500, 12px, caps, 0.08em |
| Sentence-case text: handles, channel names, places, timestamps, counts in a sentence, notes, tooltips, publication names | **Small:** Inter 400, 13px; add `font-variant-numeric: tabular-nums` where numbers align |
| Bold numerals (stats, counts shown large) | **Inter 700** at a type-scale size (48, 36, 28 or 20px), `tabular-nums`, in the heading color for its surface |
| Form inputs | **Body:** Inter 400, 16px |

Letter-spacing on mono caps is 0.08em (Tag) or 0.08–0.12em (Label); nothing outside that range. Mono text is never set below 12px or above 13px except where a component spec or interim treatment says otherwise.

### Italics (v16.2)

- **Where italic is available:** Inter Italic 400, 600 and 700, anywhere Inter is used; Merriweather italic 400 and 700, in editorial article prose. Italic uses the same sizes, weights and colors as the roman text around it.
- **When to use it is a copy decision,** set by ATLAS-EDITORIAL-STYLE-v1.md: titles of works, and other *Chicago* uses (for example, non-English words and words used as words), plus inline emphasis. Italic is never decoration, a design accent, or a way to mark a section, content type or state.
- **Source Code Pro is always upright.** Labels, eyebrows, tags, badges, card meta lines and legends are never italic, including any title inside them, which is set in plain type.
- **A title inside italic text is set upright** (the *Chicago* reverse-italic rule).
- **Markup:** titles of works use `<cite>`; emphasis uses `<em>`; other italic uses (non-English words, words as words) use `<i>`. All three render italic through the browser default; pages don't add their own `font-style` rules for them.
- **No synthesized italics.** `font-synthesis: weight` is set once on the root, so a browser never slants a font whose italic isn't loaded.

### Type Floor (v16)

- **No text below 12px anywhere:** pages, inline `style` attributes, chart and map labels, legends, tooltips, SVG and canvas text, and text written by scripts.
- **12px is Source Code Pro Tag only.** Every other text is 13px (Small) or larger.
- An embedded graphic is its own surface for color (Tier 2), but not for type: the floor applies inside it, and in scaled previews of images (see the share card in Interim Treatments).
- Where a layout can't fit text at the floor, change the layout (wrap, stack, abbreviate, hide behind a disclosure), never the size.

### Font Tokens (v16)

Pages set type only through these variables. Only `assets/css/variables.css` names a font family.

```css
/* Metric-matched local fallbacks: defined once, here, so the swap to web fonts doesn't shift layout */
@font-face { font-family: "Inter Fallback"; src: local("Arial"), local("Arimo"), local("Liberation Sans"); size-adjust: 107.5%; ascent-override: 90.1%; descent-override: 22.4%; line-gap-override: 0%; }
@font-face { font-family: "Source Code Pro Fallback"; src: local("Courier New"), local("CourierNewPSMT"), local("Liberation Mono"); size-adjust: 100%; ascent-override: 98.4%; descent-override: 27.3%; line-gap-override: 0%; }
@font-face { font-family: "Merriweather Fallback"; src: local("Georgia"); } /* measure overrides for 400 when the next article adopts it */

:root {
  --font-primary: 'Inter', 'Inter Fallback', sans-serif;               /* UI and body */
  --font-heading: var(--font-primary);                                  /* v16: every heading, every page */
  --font-mono:    'Source Code Pro', 'Source Code Pro Fallback', monospace; /* all-caps labels and tags */
  --font-prose:   'Merriweather', 'Merriweather Fallback', serif;       /* v16: editorial article body prose only */
}

html { font-synthesis: weight; }  /* v16.2: never synthesize italics */
```

*Inter and Source Code Pro fallback metrics are carried over from the For Brands and Pulse implementations (measured from the font files). These are implementation values for layout stability, not design values. `--font-editorial` and the legacy `--font-ui` alias are retired: replace uses with `--font-prose` (article body) or `--font-heading` / `--font-primary`.*

### Font Loading (v16)

- The shared `assets/js/header.js` loads the fonts for every page: Inter 400/600/700 roman and italic (v16.2), Source Code Pro 500 and Material Symbols Outlined. Until the level-set, it also loads Inter 500 roman for older text (see Interim Treatments). **Nothing else loads fonts** (v16.3: including `footer.js` and page-level `<link>` tags), except editorial article pages loading Merriweather.
- Editorial article pages also load Merriweather 400 and italic 400, plus italic 700 if the prose uses it.
- Browsers download an italic file only when a page uses it, so pages without italics carry no extra weight.
- Target state (see Enforcement): the three fonts (including Inter Italic) and the icon font are served from the site itself, and the site's content-security policy blocks fonts from anywhere else.

### Type Scale

| Level | Size | Weight | Line Height | Use |
|-------|------|--------|-------------|-----|
| Display | 48px | 700 | 1.1 | Hero headings only — homepage, landing pages. Use sparingly. *(v15: was 800)* |
| H1 | 36px | 700 | 1.2 | Page titles; large stat numerals |
| H2 | 28px | 700 | 1.25 | Section heads |
| H3 | 20px | 600 | 1.3 | Card titles, panel and drawer titles, list-item titles — often two lines in constrained widths |
| Body | 16px | 400 | 1.6 | Default reading text, ledes, intros, evidence lines |
| Small | 13px | 400 | 1.5 | Meta, timestamps, source names, creator bylines, captions and notes — 13px is the floor |
| Label | 13px | 500, Source Code Pro | 1.4 | All caps: eyebrows, section labels and instruction links. Letter-spaced 0.08–0.12em |
| Tag | 12px | 500, Source Code Pro | 1.2 (1.4 for meta lines) | All caps: tags, badges and card meta lines (date · publication). Letter-spaced 0.08em. The only size allowed below the 13px floor |

- **No separate H4 style (v16.3).** A heading element below H3 (`h4`, `h5`, `h6`) uses the H3 style when it's a title and the Label style when it's a sub-section label. Use the element that fits the document outline; the style follows the role.
- **No in-between sizes.** 14px, 15px (outside buttons), 18px, 22px and 56px aren't on the scale; map each to its role's level.
- **No level changes size by screen width (v16.3, interim until v17).** Phones use the same sizes as desktop; where a heading doesn't fit, the layout changes.
- Headlines are title case. Buttons are sentence case, Inter 600 at 15px. Copy style for editorial output (headlines, deks, subheds, numbers, titles of works) is set by ATLAS-EDITORIAL-STYLE-v1.md.

**Size variables (v16).** `variables.css` implements the scale as below, with no media-query overrides. Earlier variables that didn't match v15 (`--text-label: 14px`, `--text-micro: 11px`, `--text-body-md: 14px`, `--text-data: 14px`, `--text-micro-legacy: 12px`) are retired.

```css
:root {
  --text-display: 48px;  /* 700, lh 1.1 */
  --text-h1:      36px;  /* 700, lh 1.2 */
  --text-h2:      28px;  /* 700, lh 1.25 */
  --text-h3:      20px;  /* 600, lh 1.3 */
  --text-body:    16px;  /* 400, lh 1.6 */
  --text-button:  15px;  /* Inter 600, buttons only */
  --text-small:   13px;  /* 400, lh 1.5: the floor for everything except Tag */
  --text-label:   13px;  /* Source Code Pro 500, caps, lh 1.4, 0.08–0.12em */
  --text-tag:     12px;  /* Source Code Pro 500, caps, lh 1.2 (1.4 meta lines), 0.08em */
}
```

**Pulse card hierarchy — required implementation pattern:**
- Article title → H3 (20px / 600)
- Creator name → Small (13px / 400)
- Date · Publication → Tag size (12px / 500 Source Code Pro, all caps, step 5 `#5e5e5e`, line height 1.4). Not 13px: at Label size the mono caps outweigh the creator name above it.
- A card's lede or evidence line (the sentence summarizing a story) → Body (16px / 400), with no colored bar (v16.3).

### Font Weights in Use
- 400 (regular)
- 500 (medium) — Source Code Pro labels and tags only. *v16: Inter 500 is off-system; map it to 400 (text) or 600 (emphasis, UI).*
- 600 (semibold)
- 700 (bold)
- ~~800 (extrabold)~~ — retired in v15. ~~900~~ is likewise off-system.
- *Italic (v16.2):* Inter 400, 600 and 700; Merriweather 400 and 700. Never Source Code Pro.

---

## Spacing & Layout

### Base Unit
Base spacing unit: **4px**

### Spacing Scale
```
xs:  4px
sm:  8px
md:  16px
lg:  24px
xl:  32px
2xl: 48px
3xl: 96px
```

**3xl (96px)** — added Jul 2026 for the footer redesign's column gutter. Use for any layout needing a generous gutter.

```css
:root {
  --space-xs:  4px;
  --space-sm:  8px;
  --space-md:  16px;
  --space-lg:  24px;
  --space-xl:  32px;
  --space-2xl: 48px;
  --space-3xl: 96px;
}
```

### Layout Container (v16.3)

**One container for the whole site.** Every section's content (the header, the "Research from the Atlas" strip, every page section and the footer) sits in the same container, so all content lines up on one left edge and one right edge at every width.

| | Value | Token |
|---|---|---|
| Maximum width (including side padding) | 1440px | `--container-max` |
| Side padding, 768px and wider | 48px | `--space-2xl` |
| Side padding, below 768px | 16px | `--space-md` |
| Content width at 1440px and wider | 1344px | — |

- **Backgrounds run edge to edge.** A section's background (a dark band, the header, the footer) fills the full window width; only its content sits in the container.
- **On wider screens** the content stays 1344px wide and the margins grow. Nothing ever extends past the container's padding.
- **The layout breakpoint is 768px.** Side padding changes only there. Components may reflow (for example, a grid going from three columns to one) at other widths, but margins don't.
- **Card grids span the container.** The 1200px card grid is retired (v16.3).
- **The text column (680px) caps running text:** intros, notes, captions, method notes and article prose. It starts at the container's left edge, not centered, except in editorial article templates, which keep their own centered reading column.
- **No section sets its own maximum width or side padding.** Sections use the container; inner layouts (grids, columns) work inside it.

```css
:root {
  --container-max: 1440px;
  --container-pad: var(--space-2xl);   /* 48px at 768px and wider */
  --measure-text:  680px;              /* the text column */
}
@media (max-width: 767px) {
  :root { --container-pad: var(--space-md); }  /* 16px below 768px */
}

.container {
  box-sizing: border-box;
  width: 100%;
  max-width: var(--container-max);
  margin-inline: auto;
  padding-inline: var(--container-pad);
}
```

*This replaces v16.2's container (1440px with 16px inner padding at every width) and its 1200px card grid. The footer is no longer the reference for the header: both use the container.*

### Header Nav Spacing (Aug 2026, updated v16.3)

| Gap | Token | Value |
|---|---|---|
| Logo → search bar | `2xl` | 48px |
| Search bar → first nav link | `2xl` | 48px |
| Between nav links (Pulse / For Brands / Research & Writing / How it works / About) | `xl` | 32px |

Search bar capped at roughly 320–360px rather than flexing to fill available space. If cramped, fall back to `lg` (24px) between nav links. Below 1280px the nav moves into the phone menu.

### Border Radius
```
card:     6px
button:   6px
input:    6px
tag:      6px   (v15: was 9999px pill)
sheet:    6px 6px 0 0   (a bottom sheet's top corners; v16.3)
circle:   50%   photos, avatars and status dots only
```

One radius for everything rectangular. Pills are retired. Bars inside charts and graphics have no radius.

### Max Content Width
```
container:    1440px — including side padding (see Layout Container)
text column:  680px  — running text and editorial reading contexts; approx 70 characters at 16px body
```

---

## Iconography

- **Icon set:** Material Symbols Outlined
- **Fill states:** Outlined by default, everywhere. **Toggle/action icons only** — save, follow, bookmark, and similar binary-state affordances (e.g. "add to pack") — switch to **filled** when active. **Persistent navigation and section icons stay outlined at every state**, with selection carried by color only (acid green on dark surfaces, Dark Olive on light).
- **Close and dismiss** controls use the `close` icon, never a text "×" character.
- **Touch targets:** 44×44px minimum.
- **Icon size defaults:**

| Context | Size |
|---------|------|
| Nav | 24px |
| Card header | 24px |
| Inline / body | 18px |
| Section header | 28px |

---

## Component States

**Green means interaction (v15).** Buttons, tags, instruction links and nav rest in monotones. Green appears on hover, press and selected. Two deliberate exceptions rest in green: body links on light surfaces (Dark Olive, underlined) and eyebrows on dark surfaces (Acid Green allowed; not clickable). Nothing else rests in green: not headlines, numerals, tags or decorative bars.

### Interactive States

Use these names in code comments and reviews. Avoid "active," which means "being pressed" in CSS (`:active`) but "current page" in conversation.

| State | Meaning | CSS |
|---|---|---|
| Rest | Nothing happening | — |
| Hover / press | Pointer over it, or being clicked or tapped. Treated identically | `:hover`, `:active` |
| Selected | Current page, tab or filter. Persists | `[aria-current]`, `[aria-pressed="true"]`, `[aria-selected="true"]` |
| Focus | Reached by keyboard | `:focus-visible` — `2px solid #97d600` on dark, `2px solid #5d7400` on light, offset `2px` |
| Disabled | Unavailable | `[disabled]`, `[aria-disabled="true"]` |

On touch devices there's no hover; press gives the Acid Green feedback.

### Buttons (v15 — two styles)

Both styles: 44px min height, 6px radius, Inter 600 15px, sentence case, padding `0 20px`. Both turn Acid Green on hover and press.

**Primary button** — the main action in a group (Search, Sign up, Send). One primary per group.

| State | Light surfaces | Dark surfaces |
|---|---|---|
| Rest | `#303030` fill, `#ffffff` text, `1px solid #5e5e5e` | `#303030` fill, `#ffffff` text, `1px solid #909090` |
| Hover / press | `#ceff00` fill and border, `#000000` text | Same |
| Selected | `#ffffff` fill, `#000000` text, `1px solid #000000` | `#ffffff` fill, `#000000` text, `1px solid #ffffff` |
| Selected + hover | `#ceff00` fill and border, `#000000` text | Same |
| Focus | Rest or current state + `2px solid #5d7400` ring, offset 2px | + `2px solid #97d600` ring, offset 2px |
| Disabled | No fill, `#909090` text, `1px solid #c6c6c6` | No fill, `#5e5e5e` text, `1px solid #303030` |

**Secondary button** — filters and other repeated options (beats, content-type filters, tabs shown as buttons, the lens tabs in a Pulse panel). A row of them stays light so it doesn't compete with the primary action.

| State | Light surfaces | Dark surfaces |
|---|---|---|
| Rest | `transparent` fill, `#000000` text, `1px solid #303030` | `transparent` fill, `#ffffff` text, `1px solid #909090` |
| Hover / press | `#ceff00` fill and border, `#000000` text | Same |
| Selected | `#000000` fill and border, `#ffffff` text | `#ffffff` fill and border, `#000000` text |
| Selected + hover | `#ceff00` fill and border, `#000000` text | Same |
| Focus | + `2px solid #5d7400` ring, offset 2px | + `2px solid #97d600` ring, offset 2px |
| Disabled | No fill, `#909090` text, `1px solid #c6c6c6` | No fill, `#5e5e5e` text, `1px solid #303030` |

Selected is inverted (solid) rather than white, because a white fill would look identical to the outline at rest on a white surface.

Contrast: white on `#303030` 13.2:1; black on Acid Green 17.9:1; black on white 21:1; rest outlines pass 3:1 on both surfaces (`#303030` 13.2:1 on white, `#909090` 6.6:1 on black). There is no separate hover tint: Acid Green is the hover.

**Buttons vs tags:** buttons are 44px, Inter 600 sentence case and respond to hover; tags are 12px Source Code Pro caps (about 20px tall) and never respond to hover. Tags are a fill or an outline, never both.

**Dark-surface variants apply automatically** inside a dark section marked `data-surface="dark"` (or its alias `.on-dark`). No other class marks a dark surface (v16.3).

### Links (v15)

| Type | Type style | Light: rest → hover/press | Dark: rest → hover/press |
|---|---|---|---|
| Instruction link (MORE TECH →, VIEW IN ATLAS →, BRIEF YOUR TEAM ON POLITICS →) | Label: Source Code Pro 500, 13px, all caps, always ends in ` →` | `#303030` → `#5d7400`, underlined | `#ffffff` → `#ceff00`, underlined |
| Body link (inside a sentence) | Inherits surrounding text | `#5d7400` underlined → `#000000` underlined | `#ffffff` underlined → `#ceff00` underlined |

Underline: 1px, offset 3–4px. Selected instruction links (e.g. a current sub-page) use the hover color with the underline kept on. Body links stay underlined at rest so they never rely on color alone (WCAG 1.4.1).

**Standalone action links (v16.3)** are instruction links or buttons. A sentence-case link on its own (not inside a sentence) isn't used. Titles that link to an article (a card title, a pick, a list item) are body links in the title's type style.

### Nav (v15)

| State | Header (white) |
|---|---|
| Rest | Step 6 `#303030` |
| Hover / press | `#5d7400`, underlined |
| Selected (current page) | `#5d7400`, 2px underline, offset 8px |

Nav icons stay outlined at every state; selection is carried by color and underline.

### Cards (v16.3)

- Three sizes with identical structure; card consistency is absolute. Feature treatments go on containers, never on cards.
- **On light surfaces:** `--color-surface` (step 1) fill, 1px `--color-border` outline, 6px radius.
- **On dark sections:** `--color-surface-dark` (step 7) fill, 1px `--color-border-on-dark` (step 5) outline, 6px radius; text and links use the dark-surface roles. White cards aren't used on dark sections.
- **Card States:** Default; Hover; Selected (in pack-builder mode).

---

## Logo Usage

Per the 2026 Style Guide (Atlas-Style_Guide_October_2026_v1.pdf):
- Logo asset library: mirrored in Google Drive (folder `1BT48q5ng6FN0Y0e_XllWvNrI0LFmL_tN`) and Dropbox (linked from the style guide). Both hold the same files; one is a backup of the other.
- **Web SVG logos** (header, footer and other `_web.svg` lockups): Google Drive folder https://drive.google.com/drive/folders/1p0i7PuLqrpOxcrHt0MEKGk1ghnzPXYgv. Pull SVGs for the site from here; the repo copy is what ships.
- Transparent PNGs sized at 500×500px (icons) and 3000×3000px (full logos)
- Contact james@journalismatlas.com for larger sizes or alternate formats

### Header logo

`Atlas_logo_lockup_horizontal_blk_web.svg` on the white header, on every page (v16.3). `Journalism_Atlas_wordmark_horizontal_lockup_black.svg` is not a listed asset and isn't used. `Atlas_logo_lockup_horizontal_wht_web.svg` (identical geometry, white fill) is kept for dark materials. Neither file responds to CSS `color` — swap the file, don't recolor it.

### Footer logo

- `Atlas_logo_lockup_stacked_wht_web.svg`, white fill, sized to roughly one nav column's width per `footer-redesign-spec.md`. Set dimensions on the `img`/`svg` element directly, not the container. `Journalism_Atlas_wordmark_stacked_white.svg` is superseded in footer use.
- The footer's vertical divider rules are a deliberate design element (see `footer-redesign-spec.md`), not a recurrence of the May 2026 `border-right` bug.

**Available logo variants (in repo):**
- `Journalism_Atlas_logo_black.png`
- `Journalism_Atlas_logo_acid_green.png`
- `Journalism_Atlas_logo_dark_gray.png`
- `Journalism_Atlas_logo_light_gray.png`
- `Journalism_Atlas_wordmark_lockup_black.png`
- `Journalism_Atlas_wordmark_lockup_white.png`
- `Journalism_Atlas_wordmark_stacked_black.png`
- `Journalism_Atlas_wordmark_stacked_white.png` *(superseded in footer use — leave in repo)*
- `Journalism_Atlas_wordmark_stacked_gray.png`
- `Journalism_Atlas_wordmark_stacked_green_white.png`
- `Journalism_Atlas_icon_green_transparent.png`
- `Journalism_Atlas_icon_black_transparent.png`
- `Journalism_Atlas_icon_white_transparent.png`
- `Journalism_Atlas_favicon.png`
- `Atlas_logo_lockup_horizontal_blk_web.svg` *(header)*
- `Atlas_logo_lockup_horizontal_wht_web.svg` *(dark materials)*
- `Atlas_logo_lockup_stacked_wht_web.svg` *(footer)*

---

## Accessibility

- WCAG 2.1 AA + Material Design 3. 4.5:1 for body text; 3:1 for large text and UI components.
- 13px type floor (12px Source Code Pro at weight 500 excepted for tags, badges and card meta lines); 44×44px touch targets. The floor applies everywhere, including graphics, inline styles, scaled previews and script-written text (see Type Floor).
- Text colors are role variables, never opacity-based (see Text colors).
- Body links stay underlined at rest (never color alone). Every interactive element has a visible `:focus-visible` ring.
- Gray step 5 is the lightest step for body or small text on white. Step 4 (3.2:1) is large text and UI only.
- Acid Green and Lime Green are never text, icons or thin strokes on light surfaces. Use Dark Olive there (see Greens by Surface).
- Italics never carry meaning on their own (v16.2). Titles use `<cite>` and emphasis uses `<em>`, so the markup says what the italic means.
- Registered infographics keep text contrast, focus and keyboard access (see Infographic Exception).
- Atlas tokens don't apply to Project C — check projectc.biz/style-guide before flagging its brand choices.

## Enforcement (v16, updated v16.3)

The rules are enforced by the build, not by memory.

1. **`scripts/check_brand.py` runs in every build.** `build-dist.sh` runs it before copying files; a failure stops the Cloudflare deploy. It checks against allowlists, so anything not named in this file fails:

| Rule | Fails on |
|---|---|
| `font-family` | Any family not on the font allowlist, in CSS, inline styles, Google Fonts links, `@font-face` or canvas fonts |
| `font-literal` | A font family named on a page instead of `var(--font-*)` |
| `font-load` (v16.3) | A font loaded anywhere but `header.js` (and Merriweather on editorial article paths) |
| `serif-scope` | Merriweather or a serif token outside an editorial article path |
| `serif-heading` | A serif on a heading-like selector, anywhere |
| `font-size` | Text below 12px, including inline styles and canvas fonts |
| `font-scale` (v16.3) | A text size not on the Type Scale (15px allowed only on `.btn`), including SVG and canvas text; or a media query that changes a `--text-*` variable. Registered infographics and the share card interim treatment are checked against their entries |
| `font-weight` | 800 or 900 |
| `weight-by-family` (v16.3) | Source Code Pro at any weight but 500; Inter at 500 in new code (existing uses are in the baseline until the level-set) |
| `mono-italic` (v16.2) | `font-style: italic` or `oblique` in a rule or inline style that sets `var(--font-mono)`, on a Label, Tag or eyebrow class, or a Source Code Pro italic in a Google Fonts link or `@font-face` |
| `radius` (v16.3; replaces `pill-radius`) | Any `border-radius` other than 0, 6px, `6px 6px 0 0` or 50% |
| `color` | A hex color not in Tiers 1–5 or the two monotone scales |
| `lime-text` | Lime Green as a text color |
| `acid-on-light` (v16.3) | Acid Green as a `color`, `border`, `outline` or `stroke` on a light surface (fills and tints are allowed) |
| Tints (v16.1) | Acid or Lime with transparency is allowed in non-text properties (see Tints); as a text color it fails |
| `surface-class` (v16.3) | A section with a dark background that isn't marked `data-surface="dark"` or `.on-dark`; or any other dark-surface class (for example, `.on-dark-soft`) |
| `container` (v16.3) | A section-level element setting its own `max-width` or horizontal padding instead of using `.container` |
| `shared-chrome` (v16.3) | A public page that doesn't load `header.js` and `footer.js`, or that styles `.top-nav`, `.mobile-menu`, `.atlas-strip` or `.site-footer` (or their children) outside `header.css` |
| `var-drift` (v16.3) | A value in `variables.css` that differs from this file (for example, `--space-3xl`, `--touch-target-min`, the focus-ring variables) |

Inter italic (400, 600, 700) and Merriweather italic (400, 700) pass the `font-family` rule. Whether an italic is used where the editorial style calls for it is an editorial review, not a build check. Paths in the Exceptions register are exempt from the rules their entry allows.

2. **Ratchet, then strict.** Today's site has known violations, recorded in `scripts/brand-baseline.json`. The build fails if any file gains a violation; fixing one lowers the count. When a file reaches zero, it stays at zero. **New rules (v16.3) start with their own baseline counts,** except on the files the v16.3 brief fixes (Pulse, the home page, `header.css`, `header.js`, `footer.js`, `variables.css`, `components.css`), which must reach zero for every rule in the v16.3 deploy. The target is `--strict`: zero violations site-wide, except the Exceptions register.
3. **Protected files (deferred in v16.1).** Until the site is level-set, Justin makes every change in the repo and nothing waits on James's GitHub access; the build check is the lock. After the level-set, `.github/CODEOWNERS` names James as required reviewer for this file, the brand guide, the editorial style, `assets/css/variables.css`, `scripts/check_brand.py`, `scripts/brand-baseline.json`, `build-dist.sh`, `_headers`, `CLAUDE.md`, `WORKFLOW.md` and `.github/`. With branch protection on `main`, none of them change without James's approval, and nothing merges if the check fails.
4. **Browser-level lock (final phase).** Once the type consolidation is complete and the check passes `--strict` for fonts, the three fonts (including Inter Italic and Merriweather italic) and the icon font are self-hosted under `/assets/fonts/`, and `_headers` sets a content-security policy that allows fonts and stylesheets from the site only. Paths in the Exceptions register are exempted from that policy.

---

## Canonical Files (v16)

One location for each design document. Anything else is history.

| File | Location | Status |
|---|---|---|
| Design tokens | `docs/design/DESIGN-TOKENS-v16.3.md` | Canonical |
| Brand guide | `docs/design/ATLAS-BRAND-GUIDE-v5.3.md` | Canonical |
| Editorial style | `docs/design/ATLAS-EDITORIAL-STYLE-v1.md` | Canonical for copy in editorial output. Sets no design values |
| Design rules for Claude Code | `docs/design/CLAUDE-DESIGN-RULES.md` | Restates this file; no provisional or additional rules |
| DESIGN-TOKENS-v16.2.md, ATLAS-BRAND-GUIDE-v5.2.md | `docs/design/archive/` | Superseded by v16.3 / v5.3 |
| DESIGN-TOKENS-v16.1.md, ATLAS-BRAND-GUIDE-v5.1.md and earlier | `docs/design/archive/` | Superseded |
| CSS tokens | `assets/css/variables.css` | Canonical implementation of this file |
| Shared header and footer | `assets/js/header.js`, `assets/js/footer.js`, `assets/css/header.css` | The only header and footer on public pages |
| Brand check | `scripts/check_brand.py`, `scripts/brand-baseline.json` | Canonical |
| Print, logo and palette reference | `Atlas-Style_Guide_October_2026_v1.pdf` (Dropbox / Drive) | Canonical for logos and print color |
| Session rules for Claude Code | `CLAUDE.md`, `WORKFLOW.md` | Must match this file |
| `pulse_tokens.md` | `docs/design/archive/` | Superseded; page-local tokens are off-system |
| `README.md` § Design System | Replaced by a pointer to this file | Was outdated (Hanken Grotesk, `#CCFF00`) |
| `james-design-principles.md` / `.pdf` | Root, `docs/`, `_reference/` | Principles stand; where any value conflicts with this file, this file wins. One copy to be kept |
| Dated briefs and ledgers (`docs/briefs/`, `*_ledger.md`, `docs/V1x-*`) | As they are | Implementation records. Older values in them are superseded |

---

## Notes & Decisions Log

| Date | Decision | Rationale |
|------|----------|-----------|
| Feb 2026 | Hanken Grotesk as primary font | Clean, geometric, works well at small sizes for data-dense UI — *superseded Sep 2026* |
| Feb 2026 | Acid green `#ceff00` as primary accent | Brand differentiation, energy, established in Style Guide |
| May 2026 | DM Mono confirmed as monospace font | Replaces JetBrains Mono — *superseded Jul 2026* |
| May 2026 | Merriweather retired from active font stack | No current serif use case — *reactivated Sep 2026* |
| May 2026 | Spacing base unit confirmed as 4px | Per HOW_WE_BUILD.md |
| May 2026 | Border radius: 6px cards/buttons, 9999px pills/tags | Per HOW_WE_BUILD.md — *pills superseded Oct 2026 (v15)* |
| May 2026 | Material Symbols Outlined confirmed as icon set | Replaces earlier Material Icons reference |
| May 2026 | Icon sizes locked: nav 24px, card header 24px, inline 18px, section header 28px | M3 standard sizing adapted for data-dense UI |
| May 2026 | Error state `#f50000` | Needs to grab attention immediately; M3 baseline `#b3261e` too dull — *superseded Nov 2026 (v16.1)* |
| May 2026 | Muted/disabled `#9e9e9e` | Balanced contrast on light and dark surfaces — *superseded Oct 2026* |
| May 2026 | Border/divider `#bdbdbd` | Readable, appropriately subtle 1px lines — *superseded Oct 2026* |
| May 2026 | Secondary text (dark surfaces) `#bdbdbd` | Small all-caps labels need more than the bare AA floor — *superseded Oct 2026* |
| May 2026 | D3 viz color array locked (15 confirmed + 3 reserve) | See ATLAS_VIZ_COLORS.md for full decisions log |
| May 2026 | Politics & Govt → `#78909c` warm slate | Red/blue carry partisan US associations |
| May 2026 | Environment → `#26a69a` teal-green | Prevents confusion with brand greens |
| May 2026 | Acid green excluded from viz palette | Reserved for CTAs and active states only |
| May 2026 | Site header always `#000000` | Site-wide constant — *superseded Oct 2026* |
| May 2026 | Footer logo height standard: 40px | *Superseded Jul 2026* |
| May 2026 | Card feature treatments apply to containers, never cards | Cards stay consistent; clicks stay on-site |
| May 2026 | Type scale locked: Display 48 / H1 36 / H2 28 / H3 20 / Body 16 / Small 13 / Micro 11 | ~1.25 ratio above body, tighter below for data-dense contexts — *Display weight and Micro superseded Oct 2026 (v15)* |
| May 2026 | H3 at 20px/600 | Restores Pulse card hierarchy |
| May 2026 | Micro at 11px requires weight 500 minimum | Legibility of small all-caps labels; letter-spaced 0.08–0.1em — *superseded Oct 2026 (v15)* |
| May 2026 | Line heights specified per level | Tighter at large sizes, looser at reading sizes |
| May 2026 | Max content widths locked: 1440 / 1200 / 680px | Stop sprawl on 27" monitors; Wired benchmark — *1200px card grid retired Nov 2026 (v16.3)* |
| May 2026 | Focus ring: `2px solid #97d600`, offset `2px` | On-system, WCAG AA compliant |
| May 2026 | Footer `border-right` cleared on logo container; height targets the `img` | Selector precision — earlier fixes missed the container |
| Jul 2026 | Source Code Pro replaces DM Mono | Footer redesign |
| Jul 2026 | Footer logo → `Atlas_logo_lockup_stacked_wht_web.svg`, sized to ~one nav column | Footer redesign |
| Jul 2026 | Header logo → `Atlas_logo_lockup_horizontal_blk_web.svg` | Header lockup moved to SVG |
| Jul 2026 | Footer column dividers are deliberate | Not a regression of the May 2026 bug |
| Jul 2026 | New spacing token 3xl (96px) | 2× 2xl; footer gutter |
| Aug 2026 | Hero/first-module sections must use the 1440px container | Implementation regression on five pages |
| Aug 2026 | Header constrained to the footer's container; header nav spacing table added | Header/footer inconsistency — *superseded Nov 2026 (v16.3): both use one container* |
| Aug 2026 | Container inner padding 16px (`md`) | Breathing room on laptops near 1440px — *superseded Nov 2026 (v16.3): 48px at 768px and wider* |
| Sep 2026 | Primary/UI font: Hanken Grotesk → Inter | Legibility on data-heavy text; closest Google Font to Neue Haas Grotesk; full 400–800 weights |
| Sep 2026 | Merriweather reactivated as paired editorial serif | Screen-legible pairing with Inter; Georgia and Newsreader passed over |
| Sep 2026 | Icon fill-on-select scoped to toggle/action icons | Shape change is an unambiguous click confirmation; nav icons stay outlined |
| **Oct 2026** | **Neutral and Cool 8-step monotone scales replace all previous grays** | The ad-hoc grays (`#313131`, `#efeff2`, `#6b6b6b`, `#9e9e9e`, `#bdbdbd`, `#a8a8a8`) had accumulated role by role. Two consistent scales give every surface, text and border role a defined step, with matched values across scales so they're interchangeable. Neutral step 4 set to `#909090` to keep the 144 base consistent with Cool. |
| **Oct 2026** | **Site uses the Cool scale for semantic roles** | `#efeff2`, the outgoing background, already had a cool cast; Cool step 2 is the closest match, so the visual shift is minimal. — *superseded Oct 2026 (v15)* |
| **Oct 2026** | **Role remapping** | Primary text → step 6 (13.1:1). Secondary text on light → step 5, darker than `#6b6b6b`, improving contrast (6.4:1 on white). Secondary text on dark → step 3 (12.4:1 on black), absorbing `#bdbdbd` and `#a8a8a8`. Muted/disabled → step 4. Borders → step 3 on light, step 5 on dark. |
| **Oct 2026** | **Step 4 restricted to large text, UI elements and presentation backgrounds** | 3.2:1 on white — passes for large text and UI, fails for body text. |
| **Oct 2026** | **Five-tier color structure: Core brand, Monotones, Brand secondary, Data categories, System** | Brand colors express; data colors encode. Separating by job prevents a decorative color being read as a category. |
| **Oct 2026** | **`#ffaa00` confirmed as Atlas brand orange; replaces `#ff9600` everywhere** | Style guide values corrected to sRGB 255, 170, 0 / CMYK 0, 33, 100, 0. One orange across brand and code. |
| **Oct 2026** | **Dark Olive `#5d7400` retired from UI** | Stays in the brand palette for design elements only. — *narrowed Oct 2026 (v13)* |
| **Oct 2026** | **Site header: black or white** | The "always black" constant had become fluid in practice. — *superseded Nov 2026 (v16.3): white on every page* |
| **Oct 2026** | **New asset: `Atlas_logo_lockup_horizontal_wht_web.svg`** | White header logo for the black-header option; identical geometry to the black version. Kept for dark materials after v16.3. |
| **Oct 2026** | **Reserve slots A/B/C flagged as near-duplicates of brand secondary colors** | `#ea80fc`/`#ff66ff`, `#40c4ff`/`#00e5ff`, `#ffab40`/`#ffaa00`. Before activation, darken and either align with or clearly separate from the secondary color. |
| **Oct 2026 (v13)** | **Greens by surface: Acid and Lime Green are fill-only on light surfaces** | Both fail the 3:1 non-text minimum on white (1.2:1 and 1.8:1). On light surfaces they work only as fills with black or step-6 text on top. On dark surfaces they keep their existing roles. |
| **Oct 2026 (v13)** | **Dark Olive `#5d7400` returns to the UI as the green for text, icons and thin strokes on light surfaces** | The only existing brand green that passes on light surfaces (5.3:1 on white, 4.6:1 on step 2). It's still never a fill, CTA background or hover fill. |
| **Oct 2026 (v13)** | **Focus ring is Dark Olive on light surfaces** | The Lime Green ring fails 3:1 on white. Lime stays the focus ring on dark surfaces. |
| **Oct 2026 (v14)** | **Site header: white is the default; black when a page needs it** | White is the live look, so the default causes no visible change. — *black option retired Nov 2026 (v16.3)* |
| **Oct 2026 (v14)** | **Inline links: Dark Olive, underlined, on light surfaces; white, underlined, on dark** | Keeps green as the signal for "interactive" on light surfaces at a passing ratio (5.3:1). |
| **Oct 2026 (v14)** | **Color variables migrate by role; `--color-accent` isn't repointed in place** | Repointing it would change every use at once; explicit names plus a by-role migration keeps each change deliberate. |
| **Oct 2026 (v14)** | **All grays outside the two scales are off-system** | A staging audit found ~107 other colors in use, including an unintended warm-gray family. — *target scale changed to Neutral in v15* |
| **Oct 2026 (v14)** | **Charts move to `ATLAS_VIZ_COLORS` as a separate project** | No category colors are in live code yet; charts currently use brand secondary colors. The move needs Ryan's taxonomy mapping first. |
| **Oct 2026 (v13)** | **`#bdbdbd` mapping clarified by role** | Text → step 3; border on light → step 3; border on dark → step 5. |
| **Oct 2026 (v13)** | **Tier 2 contrast figures show both scales** | Both are shown (e.g. 13.2 / 13.1:1). |
| **Oct 2026 (v14)** | **Primary CTA: acid at rest and active, lime on hover, black text** | — *superseded Oct 2026 (v15)* |
| **Oct 2026 (v15)** | **Site moves from the Cool to the Neutral scale** | Part of an ongoing evaluation of the brand as the site expands in new directions. Contrast is matched across scales (within 0.1). |
| **Oct 2026 (v15)** | **Cool becomes the graphics scale; an embedded graphic is its own surface** | Gives Cool a defined job and resolves the one-scale-per-surface rule for charts placed on pages. |
| **Oct 2026 (v15)** | **Off-system grays snap to Neutral** | Follows the site scale. |
| **Oct 2026 (v15)** | **No color coding by section or content type** | Tier 3 can't carry meaning and Tier 4 hexes already mean beats. |
| **Oct 2026 (v15)** | **Tags split by job: category tags Tier 4; content-type and status labels monotone** | Keeps "data colors encode" true: only beat categories get a color. |
| **Oct 2026 (v15)** | **Tags are fill or outline; buttons are separated from tags by size, case and typeface** | Buttons and tags can't be confused even when both are outlined. Beat color moves to a dot so every tag passes contrast. |
| **Oct 2026 (v15)** | **Secondary (outline) button for filters and repeated options** | A row of nine solid beat buttons competed with the Search button. Selected inverts to solid so it stays visible on white. |
| **Oct 2026 (v15)** | **Green means interaction** | Buttons rest in gray and turn Acid Green on hover and press. Lime Green is reduced to the dark-surface focus ring so focus stays distinct from hover. |
| **Oct 2026 (v15)** | **Hover and press treated the same** | One clear Acid Green change is easier to read, and touch devices have no hover anyway. |
| **Oct 2026 (v15)** | **Selected is its own state: inverted button, or green with 2px underline for nav** | Without it, "pointing at" and "currently here" would look identical. |
| **Oct 2026 (v15)** | **Instruction links: Source Code Pro caps, → arrow, underline on hover** | The arrow separates links from eyebrows. |
| **Oct 2026 (v15)** | **One radius: 6px; pills retired** | 6px gives a more definite corner. Pills read too round. |
| **Oct 2026 (v15)** | **Weight 800 retired; Display to 700** | Inter is heavier than Hanken Grotesk, so 700 does the same job. |
| **Oct 2026 (v15)** | **All-caps labels move to Source Code Pro 500 (13px labels, 12px tags)** | One typeface for all UI chrome. |
| **Oct 2026 (v15)** | **Pulse card date · publication line at 12px, not 13px** | At 13px the mono caps outweighed the creator name; 12px stays secondary and matches the beat tag. |
| **Oct 2026 (v16)** | **Design values are locked; Justin decides everything else** | Locking values to this file, and enforcing them in the build, means a brief can't move them. |
| **Oct 2026 (v16)** | **Font allowlist: Inter, Merriweather, Source Code Pro (plus Material Symbols for icons)** | A blocklist always misses the next font; an allowlist doesn't. |
| **Oct 2026 (v16)** | **Headings are always Inter; Merriweather is article body prose only** | Watershed is the model: serif for reading, Inter for structure. |
| **Oct 2026 (v16)** | **Monospace by role; sentence-case mono and bold mono numerals become Inter** | Mapping them to existing Inter levels adds no new values. |
| **Oct 2026 (v16)** | **Type floor applies everywhere, including graphics** | One floor with no surface exceptions is simpler to check and meets WCAG intent. |
| **Oct 2026 (v16)** | **Footer type specified; one footer site-wide** | The footer ran at 9–10px, and five lab and partner pages added a second 9px "Powered by" strip at 22% white. |
| **Oct 2026 (v16)** | **Inter 500 off-system** | v15 already limited 500 to Source Code Pro. |
| **Oct 2026 (v16)** | **Opacity-based text colors off-system** | White at 18–45% opacity fails contrast and varies with the surface. |
| **Oct 2026 (v16)** | **Exceptions register: Nodes and Networks (co-branded), internal Google Form mock-up** | Named by path so the exception can't spread. — *narrowed Nov 2026 (v16.3)* |
| **Oct 2026 (v16)** | **Enforcement: allowlist check with a ratchet baseline, CODEOWNERS, then a font content-security policy** | Rules in documents depend on every session reading them; a build check doesn't. |
| **Nov 2026 (v16.1)** | **Error red `#b3261e`, one red site-wide; fill only on dark surfaces** | `#f50000` is below 4.5:1 on white and the page background; `#b3261e` is 6.5:1 on white and 5.7:1 on `#efefef`. |
| **Nov 2026 (v16.1)** | **No dark mode until the site is consistent** | Pulse shipped a page-only dark mode with undefined colors. Consistency comes first. |
| **Nov 2026 (v16.1)** | **Acid and Lime tints allowed in non-text properties until v17** | Records about 144 existing hover and overlay tints with no visible change. |
| **Nov 2026 (v16.1)** | **Provisional rules withdrawn; rules live only in this file** | Rules added outside the token file contradicted v16 and blocked the Pulse and For Brands fix. |
| **Nov 2026 (v16.1)** | **Interim treatments for live signals, warnings, phone Display size, dark-masthead strokes and tab strips** | Lets the level-set finish using existing values; v17 decides the permanent treatments. |
| **Nov 2026 (v16.1)** | **GitHub code-owner review deferred until after the level-set** | The build check remains the lock. |
| **Nov 2026 (v16.2)** | **Inter Italic 400, 600 and 700 added to the allowlist** | The editorial style italicizes titles of works. Matching all three roman weights lets a title be italic in body text and at every heading level. |
| **Nov 2026 (v16.2)** | **Merriweather italic widened from emphasis to inline italics in prose** | This file says where italic is available; the editorial style says when to use it. |
| **Nov 2026 (v16.2)** | **Source Code Pro stays upright; titles in labels and tags are plain** | Slanting part of a label hurts legibility. |
| **Nov 2026 (v16.2)** | **No synthesized italics (`font-synthesis: weight`)** | A browser-slanted font is an off-system style the build check can't see. |
| **Nov 2026 (v16.2)** | **Co-branded reports may use partner italics; their copy follows the Atlas editorial style** | The reports are in our words, so our copy rules apply. |
| **Nov 2026 (v16.2)** | **Nodes and Networks exception names `nn/`; partner names follow the published report** | The published report's credits overrule earlier partner names. |
| **Nov 2026 (v16.2)** | **Inter 500 stays loaded, roman only, until the level-set** | Dropping it would turn text still set at 500 into 400, a visible change v16.2 didn't intend. |
| **Nov 2026 (v16.2)** | **ATLAS-EDITORIAL-STYLE-v1.md added to the canonical files** | Copy rules for editorial output sit in one place. |
| **Nov 2026 (v16.3)** | **One layout container: 1440px, 48px side padding at 768px and wider, 16px below** | Pages ran on three width systems (header 32px from the edge, Pulse sections 152px, footer 40px at 1440px; home sections between 28px and 72px), so nothing lined up. The 1440px screen is the standard. 16px left the page too tight at 1440px; 48px (`2xl`) gives it room to breathe. 16px suits phones. Both are existing spacing steps. |
| **Nov 2026 (v16.3)** | **Backgrounds edge to edge; content in the container** | Bands, the header and the footer keep their full-width presence while every piece of content shares one left and right edge. |
| **Nov 2026 (v16.3)** | **1200px card grid retired; text column caps running text** | With one container, a narrower card grid would leave an unexplained gap on the right. Long lines are what need capping, and the 680px text column does that. |
| **Nov 2026 (v16.3)** | **One layout breakpoint (768px)** | The site used seven breakpoints (1279, 899, 768, 767, 640, 600, 480px). Margins now change at one width. |
| **Nov 2026 (v16.3)** | **One header and one footer on every public page; black header retired** | Consistency is the default. Every page that could choose differently was a page that could drift. |
| **Nov 2026 (v16.3)** | **Phone menu matches the desktop nav** | The phone menu listed Submit, Partners and Contact, which the desktop header didn't. One list; the extra pages are reachable from the footer. |
| **Nov 2026 (v16.3)** | **Footer line kept as "Independent journalism is moving. We're following it."** | Changing the footer's wording is a bigger conversation for a later update. The spec now names the line the site actually uses, set in the specified style. |
| **Nov 2026 (v16.3)** | **Exceptions only for listed co-branded projects or password-protected pages** | Preview pages were outside the rules and could leak off-system design. Applying rules only "once published" was considered and rejected as complicated and error-prone. Nodes and Networks has its own header and footer by design, so co-branded projects keep their full exception. |
| **Nov 2026 (v16.3)** | **Infographic exception, registered by name** | Custom infographics sometimes need behavior outside the general UX (a cluster that fills on hover). Registering each by name keeps the exception from spreading, and the "never breaks" list keeps type, contrast and access intact. |
| **Nov 2026 (v16.3)** | **Pulse beat field: `#121212` fill, Acid dots, white labels on hover and select** | Acid dots on the light page were 1.2:1 and hard to see. On `#121212` they're about 16:1, and Acid on a dark surface is its correct use. Step 7 was chosen over step 6 as punchier. Hover and select look the same because the panel already shows what's selected; the selected cluster stays lit while others are hovered so the graphic always matches the panel. |
| **Nov 2026 (v16.3)** | **Cards on dark sections are step 7 with a step-5 outline** | Pulse had two treatments on dark (outlined dark cards and white cards). The dark card already matched v16.2's roles and is the one a future dark mode can reuse. |
| **Nov 2026 (v16.3)** | **No separate H4 style** | v16.2 named H4 without a size, and Pulse filled the gap with 18px and 20px/700. Titles use H3; sub-sections use Label. |
| **Nov 2026 (v16.3)** | **Standalone action links are instruction links or buttons** | "Brief your team on Politics" appeared as a sentence-case link in one place and a button in another. |
| **Nov 2026 (v16.3)** | **Beat tags show no dot until the category-color project ships** | The beat names on the site don't all map to confirmed Tier 4 categories, and Tier 3 can't stand for a category in a tag. A dotless tag is consistent everywhere until Ryan's mapping is done. |
| **Nov 2026 (v16.3)** | **Share card kept as shipped (interim), with weight, clipping and preview fixed** | Social images aren't defined until v17. Freezing the shipped design, fixing what broke the rules everywhere (Source Code Pro 400, clipped text, a preview below the type floor), avoids an open item. |
| **Nov 2026 (v16.3)** | **New build rules: container, shared header and footer, radius, weight by family, type scale, Acid strokes, dark-surface classes, variable drift** | Each closes a gap that let Pulse v2 or the home page ship off-system: a 100px pill radius passed `pill-radius`, Source Code Pro 400 passed `font-weight`, a second dark class broke a button, and `variables.css` had drifted (`--space-3xl` at 64px, swapped focus variables). |
| **Nov 2026 (v16.3)** | **Releases are complete packages with a go/no-go outline and no open items** | Updates with open questions slowed every release. A complete package lets Justin deploy without further input, and a no-go is reissued under the same version number because nothing was deployed. |
