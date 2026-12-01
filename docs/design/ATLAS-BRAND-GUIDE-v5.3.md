# Atlas Brand Guide — v5.3

*The Independent Journalism Atlas · Owner: James Bareham, Creative Director · November 30, 2026*

The team's complete brand reference for the website, decks, style guides, social and editorial graphics, and other brand materials. Implementation values live in DESIGN-TOKENS-v16.3.md. Copy style for editorial output lives in ATLAS-EDITORIAL-STYLE-v1.md. Logos and print color specs live in Atlas-Style_Guide_October_2026_v1.pdf.

**What changed in v5.3**

A point release with DESIGN-TOKENS-v16.3. It makes every page share one width, one header and one footer, and settles the patterns introduced by Pulse v2. It adds no colors, typefaces, sizes or weights. Everything else carries over from v5.2.

- **One page width.** Every section's content sits in one container: 1440px wide at most, with 48px margins on screens 768px and wider and 16px margins on phones. Backgrounds still run edge to edge. See Section 5.
- **One header and one footer on every public page.** The header is white everywhere; the black header is retired. The phone menu lists the same items as the desktop nav. See Section 5.
- **Exceptions are narrower.** Only co-branded projects listed by name (today, *Nodes and Networks*) and password-protected pages can depart from the rules. Preview pages follow every rule. See Section 8.
- **Infographics can be registered for an exception.** A named infographic may behave differently from standard components, but never breaks the typefaces, the type floor, text contrast, keyboard access or what our colors mean. See Section 5.
- **Interface and data copy.** A short set of rules for dates, meta lines and counts on Pulse and other interface text. See Section 2.
- **Settled patterns:** cards on dark sections, standalone action links, headings below H3, beat tags without dots for now, and the Pulse share card. See Sections 3 and 5.
- **How updates are released.** Every design update is a complete package with a go/no-go choice for Justin and no open items. See Section 8.

**Carried over from v5.2** (still in force)

- **An editorial style for our editorial output.** ATLAS-EDITORIAL-STYLE-v1.md sets the copy style for essays, long-form reports, Field Studies, Field Reports and Lab Notes. Co-branded reports follow it in full.
- **Italics.** Inter Italic 400, 600 and 700 join the typefaces, so titles of works can be italic in headlines, deks and captions as well as in article prose. Merriweather italic covers inline italics in prose. Source Code Pro is always upright.
- **Partner names.** *Nodes and Networks* is credited to the Knight Center for the Future of News and the ASU Cronkite School, as in the published report.

**Carried over from v5.1** (still in force)

- **One error red, `#b3261e`.** On light surfaces it can be text, icons, outlines or a fill; on dark surfaces it's only a fill with white text.
- **No dark mode for now.** Pages look the same whatever a visitor's device is set to. A full site dark mode is a later design initiative, once the site is consistent.
- **Acid and Lime tints** (the colors with transparency) are allowed for hover and overlay effects until v17, never for text.
- **No provisional rules.** The rules are in the design tokens and this guide, nowhere else.
- **Interim treatments** for a "live" signal, warnings, phone-size headlines, strokes on dark mastheads, tab strips and (v16.3) the Pulse share card, until v17 (DESIGN-TOKENS-v16.3, Interim Treatments).
- **GitHub review comes later.** Justin makes every change in the repo; James's review is added once the site is level-set.

**Carried over from v5** (still in force)

- **Design rules are locked.** Justin makes product, structure, copy and build decisions. Colors, type and the other design values come only from the design tokens and change only through a new version approved by James. See Section 8.
- **Three typefaces, nothing else:** Inter, Merriweather and Source Code Pro (plus Material Symbols Outlined for icons).
- **Headings are always Inter.** Merriweather is body prose in editorial articles only.
- **No text below 12px, anywhere,** including charts and legends. 12px is for Source Code Pro tags only; everything else is 13px or larger.

**Carried over from v4** (still in force)
- **The website uses the Neutral gray scale.** The Cool scale is kept for graphics. An embedded graphic counts as its own surface.
- **Green means interaction.** Acid Green marks hover, press and selected states, and may be used for eyebrow labels on dark surfaces. Lime Green is the keyboard focus ring on dark surfaces only.
- **Two button styles:** primary for main actions, secondary for filters and other repeated options. Both turn Acid Green on hover and press.
- **Tags, links and eyebrows are standardized,** with all-caps labels, tags and instruction links in Source Code Pro Medium.
- **One corner radius: 6px.** Pills are retired.
- **Headings top out at Bold 700.**
- **No color coding by section or content type.**

---

## 1. Brand Foundations

### What the Atlas is
**The Atlas is a lab.** The database, Atlas Pulse, and research papers are its outputs. Research produces the outputs—not the other way around. A lab produces solid, qualified, verified output; that's the standard every piece of brand material should signal.

| Element | Wording |
|---|---|
| Framing | The Atlas investigates and maps the human infrastructure of trust through the lens of independent journalism. |
| Tagline | The human infrastructure of trust, mapped. |
| Mission | To map independent journalism in real time and make it visible, fundable, and impossible to overlook. |
| Positioning statement | The Independent Journalism Atlas is the connective threshold between the practice of journalism and the institutions that depend on, fund, or need to truly understand it. |

- The framing is a working statement, not a tagline. The tagline always uses the comma form, never "…trust. Mapped."
- **The site footer** carries the line "Independent journalism is moving. We're following it." That's a footer line, not the tagline; whether it changes is a later decision.
- **Scope:** expanding into science, public health, and other fields of expertise is an expansion of the original idea, not a change of direction. Journalism is the beachhead; the lens stays independent journalism.
- **Standards, not ownership:** the Atlas doesn't aim to own the movement. It wants a prominent seat at the table, building the standards, templates, and coalitions the era runs on—on open standards (AT Proto, MCP, IPTC news-data standards), not platforms.

### Who the Atlas serves
Journalists, creators and credible experts on one side; the funders, platforms, and publishers who depend on, fund, or need to understand them on the other. Brand materials often serve both at once.

### AI
**"AI powered by humans"**—an inversion of the "powered by AI" platitude. AI is neutral; the experienced humans using it are the differentiator.
- The Atlas doesn't take sides in the existential good/bad AI debate. It makes the practical case that AI in experienced human hands beats AI on its own.
- Show it, don't claim it: describe the human judgment in the loop alongside any AI automation.
- The Atlas AI ethics policy is in development. Don't quote, paraphrase, or imply it as policy.

---

## 2. Voice and Copy

### Voice
Intentional, clean, data-forward, and creator-respecting. Authoritative but not stuffy. Never startup-generic, never hype, never a Dribbble exercise.

- Lead with what the data shows; let the evidence carry the authority.
- Treat the people in the Atlas as professionals, not content.
- Prefer precise, plain words over buzzwords.

### Rules
| Rule | Correct | Avoid |
|---|---|---|
| Name | The Independent Journalism Atlas; the Atlas | Independent Journalists Atlas |
| "Independent" | independent journalist / independent journalism | journalist / journalism without "independent" when describing the Atlas's field |
| Starter Pack | Starter Pack | Postcard (the /postcard URL stays) |
| Em dashes | word—word | word — word |
| Database size | "about 2,400–2,500 creators" (after deduplication); always "about" in public | older figures (1,200, 1,718, 2,100, 2,364) |
| Audience | "traffic" or "visitors" (roughly 20,000–30,000 a month) | "leads" |
| Legal entity | TIJA LLC (legal and copyright lines) | older entity names |
| Internal designations | — | "Top 100 creators" in anything public |

### Interface and data copy (v5.3)
For Pulse, the database and other interface text (not editorial output):

- **Dates:** "Nov 28"; ranges "Nov 23–29, 2026" with an en dash and no spaces. Never ISO dates ("2026-11-28") in public text.
- **Meta lines:** parts separated by middle dots: "Creator · Nov 24 · Newsletter · Substack." Never hyphens.
- **Ranges and counts stay on one line** (no line break inside "Nov 1–22" or "2,993 pieces").
- **Counts from the build:** creator counts come from the build's count token. In running copy, the count follows "about" ("The Atlas maps about 2,554 verified creator-journalists"); stat tiles show the number alone.
- **"Independents" as a noun** is allowed in Pulse data lines only ("69 independents covered this week"), where the context makes the meaning clear. Everywhere else, "independent" precedes journalist or journalism.
- **Credit lines** on anything that leaves the site (share cards, exports): "The Independent Journalism Atlas."
- **No placeholder text in public:** a missing value is left out, never shown as "undefined" or "null."

### Editorial style
Editorial output follows ATLAS-EDITORIAL-STYLE-v1.md: essays (for example, Justin's "Watershed"), long-form reports, Field Studies, Field Reports and Lab Notes, in every format (web, PDF and slides). It covers headlines, subheds and deks, numbers, titles of works, and punctuation, following the *Chicago Manual of Style*, 18th edition. Co-branded reports follow it in full; only their design may differ.

Everything else (landing and product pages, Pulse, For Brands, partner pages, and interface text) follows this section and Section 3: headlines in title case, buttons in sentence case.

### The Atlas and Project C
The Atlas is the 30,000-foot research layer: it maps independent journalism as a practice and industry, including contested institutional cases. Project C is ground-level coaching of creator-journalists as individual practitioners. Separate but complementary; both verify trustworthiness, at different levels. Keep the distinction clear in all copy.

### The Atlas voice and personal voices
The Atlas voice is a shared platform voice. It's distinct from team members' personal writing (for example, Justin's Inputs and Outputs) and from Project C's voice.

---

## 3. Typography

### Three typefaces
| Role | Typeface | Use |
|---|---|---|
| Primary sans | **Inter** (400, 600, 700; italic 400, 600, 700) | Everything that isn't one of the two roles below: every heading on every page, UI, body copy, numerals, captions, pull quotes, decks, Google Docs |
| Monospace | **Source Code Pro** (Medium 500, upright only) | All-caps labels only: eyebrows, tags, badges, instruction links, card meta lines, footer and nav labels |
| Serif | **Merriweather** (400; italic 400 and 700) | Body prose in editorial articles only: essays and long-form reports. Never headings, subheads, ledes, numerals or pull quotes |
| Icons | Material Symbols Outlined | Icons only |

All are on Google Fonts. **No other typeface is used on journalismatlas.com or in Atlas materials.** Retired or never-approved fonts include Hanken Grotesk, DM Mono, JetBrains Mono, DM Sans, Playfair Display, Space Mono and Libre Baskerville, but the rule is the list above, not a list of exclusions. Weight 800 is retired. Inter 500 isn't used; weight 500 is Source Code Pro's, and it's the only weight Source Code Pro uses.

**Italics:** Inter Italic can be used wherever Inter is, and Merriweather italic in article prose. When to use italics is a copy decision set by the editorial style: titles of works, other *Chicago* uses, and emphasis. Italics are never decoration or a way to mark a section. Source Code Pro is always upright.

**Editorial articles** are essays and long-form reports published as articles (Watershed today; long-form reports built from the report template). A landing page, product page, Pulse, For Brands, partner page or City Lab is never an editorial article, however editorial its tone.

**Co-branded projects** may use their own design, including typefaces and their italics, by named exception in the design tokens (today: *Nodes and Networks*, with the Knight Center for the Future of News and the ASU Cronkite School). See Section 8.

### Type scale
| Level | Size | Weight | Line height | Use |
|---|---|---|---|---|
| Display | 48px | 700 | 1.1 | Hero headings only |
| H1 | 36px | 700 | 1.2 | Page titles; large stat numerals |
| H2 | 28px | 700 | 1.25 | Section heads |
| H3 | 20px | 600 | 1.3 | Card titles, panel titles, list-item titles |
| Body | 16px | 400 | 1.6 | Default reading text, ledes, intros |
| Small | 13px | 400 | 1.5 | Meta, bylines, timestamps, handles, captions, notes—13px is the floor |
| Label | 13px | 500, Source Code Pro | 1.4 | All caps: eyebrows, section labels and instruction links, letter-spaced 0.08–0.12em |
| Tag | 12px | 500, Source Code Pro | 1.2 | All caps: tags, badges and card meta lines (e.g. the Pulse card date · publication line), letter-spaced 0.08em |

- Headline case is title case.
- **There's no separate H4 style.** A heading below H3 is styled as H3 when it's a title, or as a Label when it labels a sub-section.
- **No in-between sizes.** Every piece of text uses one of the levels above (buttons use Inter 600 at 15px).
- **Sizes don't change by screen width** for now: phones use the same levels as desktop. Where a heading doesn't fit, the layout changes.

### The type floor
No text is smaller than 12px, anywhere: pages, charts, maps, legends, tooltips, footers and scaled previews included. 12px is for Source Code Pro tags only; all other text is 13px or larger. Where a layout can't fit text at the floor, the layout changes, not the size.

---

## 4. Color

**Brand colors express; data colors encode.** The palette has five tiers, each with one job.

### Tier 1 — Core brand (identity)
| Name | Hex | sRGB | CMYK | Use |
|---|---|---|---|---|
| Acid Green | #ceff00 | 206, 255, 0 | 24, 0, 100, 0 | Interaction: hover, press and selected states. Also eyebrow labels on dark surfaces. Never a success or "go" signal, and never decoration (a headline word, a bar, a tag). Fill only on light surfaces |
| Lime Green | #97d600 | 151, 214, 0 | 45, 0, 100, 0 | In UI, the keyboard focus ring on dark surfaces only. Otherwise brand materials |
| Dark Olive | #5d7400 | 93, 116, 0 | 65, 35, 100, 20 | Design elements; in UI, only as the green for links and for hover and selected text, icons and underlines on light surfaces. Never a fill, and never resting decoration such as a green numeral |

### Greens by surface
| | On dark surfaces | On light surfaces |
|---|---|---|
| Acid Green | Hover, press and selected: fills, text, underlines. Eyebrow labels (17.9:1 on black) | Fill only (button hover and press), with black text on top. Never text, icons or thin strokes (1.2:1 on white) |
| Lime Green | Keyboard focus ring only | Not used |
| Dark Olive | Not used in UI | Links; text, icons and underlines for hover and selected states; keyboard focus ring (5.3:1 on white, 4.6:1 on step 2) |

### Tier 2 — Monotones (structure: UI, text, surfaces)
Two 8-step scales with matched contrast. Each has a job:

- **Neutral is the website scale.** Every UI, text, surface and border role on the site uses Neutral.
- **Cool is the graphics scale.** Infographics, charts, data visualizations and editorial illustrations may use Cool.
- **Decks, social and print** may use either scale.
- **Don't mix scales on one surface.** An embedded graphic counts as its own surface, so a Cool-scale graphic can sit on a Neutral-scale page. The page around it stays Neutral.

| Step | Neutral | Cool |
|---|---|---|
| 1 | #FFFFFF | #FFFFFF |
| 2 | #EFEFEF | #EFEFF4 |
| 3 | #C6C6C6 | #C6C6CD |
| 4 | #909090 | #909097 |
| 5 | #5E5E5E | #5E5E64 |
| 6 | #303030 | #303036 |
| 7 | #121212 | #121218 |
| 8 | #000000 | #000000 |

- **Step 4** (about 3.2:1 on white): large text, UI elements and presentation backgrounds only—never body text.
- **Step 5** is the lightest step safe for body text on white.
- **Website roles (Neutral):** page background step 2 `#EFEFEF`; card background step 1 `#FFFFFF`; primary text step 6 `#303030`; headings step 8 `#000000`; secondary text step 5 `#5E5E5E` (light surfaces) or step 3 `#C6C6C6` (dark); muted/disabled step 4 `#909090`; borders step 3 `#C6C6C6` (light) or step 5 `#5E5E5E` (dark); dark sections and the cards on them step 7 `#121212`.
- **Every gray on the site is one of these steps.** Grays like `#888`, `#999` or `#d4d4d8` snap to the step for their role.
- **Site header:** white on every page (v5.3), with the black logo.
- **Buttons, links, tags and nav:** see Section 5, Interaction and Components.
- Full sRGB and CMYK values are in the style guide.

### Tier 3 — Brand secondary (expression)
For decks, social, Pulse and editorial graphics, campaigns, and print. Carries no meaning. Never used for UI states, tags or text that stands for a category.

| Top row | Bottom row |
|---|---|
| #fff700 | #806600 |
| #ffaa00 *(Atlas brand orange; replaces #ff9600)* | #b35100 |
| #ff66ff | #a100a1 |
| #ff33cc | #a1006c |
| #00e5ff | #005ea3 |

Some charts, and the home page hero beat map, still use these colors for beats until the category-color project ships. That's a known interim state, limited to graphics.

### Tier 4 — Data categories (encoding: ATLAS_VIZ_COLORS)
Each hex means one taxonomy category, wherever it appears—charts, category tags, labels. Changes require Ryan's taxonomy plus James's sign-off.

| Status | Category | Hex |
|---|---|---|
| Confirmed | Politics & Government | #78909c |
| Confirmed | Local News | #ff7043 |
| Confirmed | Technology | #ba55cc |
| Confirmed | Business & Finance | #c6a700 |
| Confirmed | Culture & Arts | #ef0e61 |
| Confirmed | Sports | #2196f3 |
| Confirmed | Health | #00acc1 |
| Confirmed | Environment | #26a69a |
| Confirmed | International | #d81b72 |
| Probable (pending taxonomy) | Criminal Justice | #e53935 |
| Probable (pending taxonomy) | Immigration | #7c4dff |
| Probable (pending taxonomy) | Science | #5b7fa6 |
| Probable (pending taxonomy) | Housing | #bf5a3a |
| Probable (pending taxonomy) | Religion / Faith | #a1887f |
| Probable (pending taxonomy) | Labor / Economy | #6a8d9b |
| Reserve (inactive) | Reserve A | #ea80fc |
| Reserve (inactive) | Reserve B | #40c4ff |
| Reserve (inactive) | Reserve C | #ffab40 |

Probable categories aren't active until the taxonomy confirms them. Reserves need darkening before activation, and each must either match or clearly separate from its nearest brand secondary color. These colors aren't in live code yet; until they are, beat tags have no color dot.

### Tier 5 — System (feedback)
| Role | Value |
|---|---|
| Error | #b3261e. Light surfaces: text, icons, outlines or fills. Dark surfaces: fill only, with white text |
| On-error | #ffffff (text on an error fill) |
| Focus ring | 2px solid #97d600 (Lime Green) on dark surfaces; 2px solid #5d7400 (Dark Olive) on light; offset 2px |
| Display accent on dark surfaces | #ffbc00 (a display color for dark surfaces, not a dark-mode color) |

Never decorative, never a category. The error red is for errors only and is distinct from the data-category reds.

### Dark mode
There is no dark mode, site-wide or on any single page. Every page looks the same whatever the visitor's device is set to. Dark *sections* on a light page (such as the Pulse picks block) are allowed; they're not dark mode. A full site dark mode is a future design initiative, considered only once the site is consistent.

### Tints
Acid Green and Lime Green with transparency may be used as hover and overlay tints (backgrounds, borders, shadows) until v17. Never as text, icons or thin lines.

### Rules across tiers
- Don't mix brand secondary and data-category colors in one composition.
- Shared hexes are allowed only when deliberate and documented. Avoid near-duplicates.
- New data categories draw from the brand secondary palette first, where contrast allows.
- Editorial annotations (for example, a "HIRED" badge) use monotones. System feedback uses Tier 5. Never conflate the two.
- Text is never transparent white or black; it always uses a monotone role.

### No color coding by section or content type
The Atlas has no per-section color coding. Pulse, For Brands, Research & Writing and Partners all use the same system above. A section's identity comes from typography and content, not from a color of its own. The same applies to content types (Essay, Field Study, Field Report, Report, Lab Note, Talk, Elsewhere): they're told apart by their labels, not by color.

Only beat categories carry color, through Tier 4 (see Tags in Section 5).

---

## 5. Layout and Components

- **Philosophy:** the Atlas is a tool, not an experience. Functionality first; legibility, clarity and scanability above all. Material Design 3 is the reference framework.
- **Spacing:** 4px base unit. xs 4 / sm 8 / md 16 / lg 24 / xl 32 / 2xl 48 / 3xl 96.
- **Radius:** 6px for everything—buttons, inputs, cards, tags and badges. No pills. Only photos, avatars and status dots are circles.
- **Icons:** Material Symbols Outlined. Filled only for active toggle/action icons (save, follow, bookmark). Sizes: nav and card header 24px, inline 18px, section header 28px. Close buttons use the `close` icon, never a typed "×".

### Page width (v5.3)
- **One container for every page.** All content—the header, the announcement strip, every section and the footer—sits in a container up to 1440px wide, so everything lines up on the same left and right edges.
- **Margins:** 48px on screens 768px and wider; 16px on phones (below 768px).
- **Backgrounds run edge to edge.** Dark bands, the header and the footer fill the window; only their content is contained.
- **Wider screens** keep the content at 1440px and grow the margins. Nothing ever goes past the margins.
- **Card grids span the container.** Running text (intros, notes, captions) is capped at the 680px text column, starting at the left edge.
- No section sets its own width or margins.

### Header and footer (v5.3)
- **One header and one footer on every public page,** with no variations. The only exceptions are co-branded projects and password-protected pages (Section 8).
- **The header is white,** with `Atlas_logo_lockup_horizontal_blk_web.svg`. The black header is retired.
- **The phone menu lists the same items as the desktop nav,** in the same order. Pages that were only in the phone menu are linked from the footer.
- **The "Research from the Atlas" strip** is part of the shared header.
- **The footer** uses `Atlas_logo_lockup_stacked_wht_web.svg` and the grid and dividers in footer-redesign-spec.md. Column titles are Labels (13px); column links and the footer line are Inter at 13px; the copyright line ("© 2026 TIJA LLC") and legal links are Tags (12px). No page adds its own footer or "Powered by" strip.

### Cards
- Three sizes with identical structure; card consistency is absolute. Feature treatments go on containers, never on cards. Clicking a card never ejects the user. Partner assets appear in page headers only.
- **On light surfaces,** cards are white with a step-3 outline. **On dark sections,** cards are step 7 (`#121212`) with a step-5 outline. White cards aren't used on dark sections.

### Infographics (v5.3)
Custom infographics, such as the Pulse beat field, sometimes need behavior outside standard components. A **registered** infographic may break component state rules, stroke weights, shape sizes and opacities, and tints on shapes. It never breaks:
- the three typefaces and their weights;
- the 12px type floor;
- text contrast;
- a visible keyboard focus ring and keyboard access;
- Acid Green meaning interaction, or Tier 4 colors meaning their beat;
- the five color tiers.

Each infographic is registered by name and path in the design tokens; calling something an infographic doesn't give it the exception. Today's register: the Pulse beat field (hovered and selected clusters fill with `#121212`, with Acid Green dots and white labels) and the home page hero beat map.

### Other components
- **Long-form reports:** Merriweather prose in the 680px text column; Inter for all UI chrome; a "Jump to" sub-nav pinned under the site header from page load; the standard header and footer, never a one-off. Spec: Atlas-Long-Form-Report-Template-2026-09.md.
- **Pulse share card:** a 1080×1080px image for Bluesky and LinkedIn, kept as shipped until v17 (DESIGN-TOKENS-v16.3, Interim Treatments). It never clips text, and its credit line reads "The Independent Journalism Atlas."
- **Profiles:** built to existing data, not aspirational data.
- **Linking:** the tool links to features, and features link back to the tool.
- **Logo assets:** mirrored in Google Drive and Dropbox (linked from the style guide).
- **Accessibility:** WCAG 2.1 AA—4.5:1 body text, 3:1 large text and UI; 13px type floor (12px Source Code Pro at weight 500 excepted for tags, badges and card meta lines), applied everywhere including graphics; text colors from the monotone roles, never transparent white or black; 44×44px touch targets. Atlas tokens don't apply to Project C; check projectc.biz/style-guide before flagging its brand choices.

### Interaction and Components

**The principle: green means interaction.** Buttons, tags, instruction links and nav rest in monotones. Green appears when someone hovers, presses or selects: Acid Green as a fill on either surface or as text on dark; Dark Olive as text and underlines on light. Lime Green is reserved for the keyboard focus ring on dark surfaces. Two exceptions are deliberate: body links rest in Dark Olive on light surfaces (with an underline, for accessibility), and eyebrows may rest in Acid Green on dark surfaces to draw attention—they aren't clickable, so they don't compete with an interaction. Nothing else rests in green.

**States** (use these names; avoid "active," which means different things in code and conversation)

| State | Meaning |
|---|---|
| Rest | Nothing is happening |
| Hover / press | Pointer over it, or being clicked or tapped. Treated the same |
| Selected | The current page, tab or filter. Persists |
| Focus | Reached by keyboard. Always a visible ring |
| Disabled | Can't be used right now |

**Buttons: two styles.** Both are 44px tall, 6px radius, Inter SemiBold 15px, sentence case, and both turn Acid Green on hover and press.

**Primary button**, for the main action (Search, Sign up, Send, Read the essay). One primary per group.

| State | Light surfaces | Dark surfaces |
|---|---|---|
| Rest | Step-6 `#303030` fill, white text, 1px step-5 `#5E5E5E` outline | Step-6 fill, white text, 1px step-4 `#909090` outline |
| Hover / press | Acid Green fill and outline, black text | Same |
| Selected | White fill, black text, 1px black outline | White fill, black text, 1px white outline |
| Focus | 2px Dark Olive ring, offset 2px | 2px Lime Green ring, offset 2px |
| Disabled | No fill, step-4 text, step-3 outline | No fill, step-5 text, step-6 outline |

**Secondary button**, for filters and other repeated options (beats, content-type filters, tabs presented as buttons, such as the lens tabs in a Pulse panel). Lighter, so a row of them doesn't compete with the primary action.

| State | Light surfaces | Dark surfaces |
|---|---|---|
| Rest | No fill, black text, 1px step-6 `#303030` outline | No fill, white text, 1px step-4 `#909090` outline |
| Hover / press | Acid Green fill and outline, black text | Same |
| Selected | Black fill and outline, white text | White fill and outline, black text |
| Focus | 2px Dark Olive ring, offset 2px | 2px Lime Green ring, offset 2px |
| Disabled | No fill, step-4 text, step-3 outline | No fill, step-5 text, step-6 outline |

A hovered selected button, of either style, still turns Acid Green.

**Tags: fill or outline, never both.** Tags aren't clickable, so they have no hover. Source Code Pro Medium 12px caps, 4px × 8px padding, 6px radius, as wide as their text (never pills or full-width bars).

| Type | Examples | Light surfaces | Dark surfaces |
|---|---|---|---|
| Content type (including platforms) | Essay, Field Study, Report, Newsletter, Website | Black text on step-3 `#C6C6C6` fill | Same |
| Status: confirmed | Checked Today, HIRED | White text on black fill | Black text on white fill |
| Status: in progress | Being Tested | Step-6 text, 1px step-6 outline | White text, 1px white outline |
| Status: excluded | Kept Separate | As in progress, dashed outline | As in progress, dashed outline |
| Beat category | Technology, Health | Step-6 text, 1px step-3 outline (an 8px Tier 4 dot returns when the category-color project ships) | White text, 1px step-5 outline |

**Buttons and tags never look alike.** Buttons are 44px tall, Inter SemiBold, sentence case, and respond to hover. Tags are 12px Source Code Pro caps, about 20px tall, and never respond to hover.

**Links**

| Type | Style | Light surfaces | Dark surfaces |
|---|---|---|---|
| Instruction link (MORE TECH →, VIEW IN ATLAS →, BRIEF YOUR TEAM ON POLITICS →) | Source Code Pro Medium 13px caps, always ends in → | Rest step 6; hover/press Dark Olive, underlined | Rest white; hover/press Acid Green, underlined |
| Body link (inside a sentence, or a linked title) | Inherits the text style | Dark Olive, underlined at rest; hover black | White, underlined at rest; hover Acid Green |

Body links stay underlined at rest so they're never marked by color alone. **A standalone action link** (not inside a sentence) is always an instruction link or a button.

**Eyebrows:** Source Code Pro Medium 13px caps, no arrow, not clickable, and never in a box or pill. Step 5 on light surfaces; step 3 or Acid Green on dark. The arrow is what separates an instruction link from an eyebrow.

**Nav:** items at rest in step 6. Hover: Dark Olive, underlined. Selected (current page): Dark Olive with a 2px underline.

---

## 6. Decks and Documents

- Inter throughout, including titles, headings, numerals and pull quotes. Merriweather only for an excerpt of editorial prose (a passage reproduced from an essay or report). Source Code Pro 500 for all-caps labels.
- No other typefaces. In Google Slides and Docs, choose Inter, Merriweather or Source Code Pro from the font menu (all are built in, including Inter Italic).
- Slide and PDF versions of editorial output follow ATLAS-EDITORIAL-STYLE-v1.md, including italics for titles of works.
- Monotones for structure, including step 4 as a presentation background where text is large. Either scale, Neutral or Cool, one per slide.
- Acid Green for a single emphasis or call to action per slide—as a fill on light slides, never as text or thin lines.
- Brand secondary colors for expressive graphics; data-category colors only where a chart encodes categories—never both on one slide.
- Logos and full color specs: Atlas-Style_Guide_October_2026_v1.pdf.

---

## 7. Products and Outputs

*The lineup is still evolving. The product shape (API, dashboard, white-label, trust signal) is undecided.*

- **Live:** the Database at journalismatlas.com (about 2,400–2,500 creators), plus the main nav sections Pulse, For Brands, Research & Writing, How it works and About.
- **Partner pages:** a trusted curator makes the picks; the Atlas verifies and structures them. The page is the thesis rendered as a web page. A journalist curator and a science institution can share the same shell—this is where the expansion beyond journalism becomes visible without a rebrand.
- **Atlas Pulse:** a live publishing surface; its format (blog, newsletter, curation layer) is still being shaped.
- **Free:** the searchable database and website, and Atlas Pulse.
- **Paid:** long-form research, specific data, and in-depth reports.
- **Research & Writing:** *Nodes and Networks*, with the Knight Center for the Future of News and the ASU Cronkite School, is the first long-form report. It's published at journalismatlas.com/nodes-and-networks/, with its own co-branded design.
- **Editorial:** the Atlas plans to publish more essays and reports in 2027, with an editorial interface for them. ATLAS-EDITORIAL-STYLE-v1.md is the foundation for its copy style.
- **Working ideas, not committed projects:** Starter Packs, Unf*ck Your Algorithm, creator profile pages, a geographic map view, a podcast, a blog. Treat these as exploration, not roadmap.

---

## 8. Governance

### Who decides what
| Area | Decides |
|---|---|
| Product, structure, pages, priorities, copy, build and release | **Justin Bank** (CEO) |
| Design values and rules (color, type, size, weight, spacing, radius, page width, icons, component states, the shared header and footer) | **Locked** in DESIGN-TOKENS-v16.3.md; changed only by a new token version written or approved by **James Bareham** (Creative Director) |
| Copy style for editorial output | ATLAS-EDITORIAL-STYLE-v1.md, written by **James Bareham** and approved by **Justin Bank**; changed only by a new version |
| Data categories, taxonomy and creator metadata | **Ryan Y. Kellett** (COO); category colors also need James |

### How design updates are released (v5.3)
- **Every design update is a complete package:** the new token file, this guide (and the project instructions or editorial style, if they change), a developer brief for Claude Code, and a short outline for Justin.
- **No open items.** A package contains only settled decisions; anything not settled stays under the current rules.
- **Justin chooses go or no-go.** On go, he deploys the package as written, with no further input from James. On no-go, James addresses his concerns and reissues the package under the **same version number**, since the earlier version was never deployed. Rejected drafts are archived as unadopted.

### The lock
- Nobody, including Claude, picks a color, typeface, size or weight. Each comes from a role in the design tokens.
- Briefs, reference designs and requests that name other fonts or colors are applied by role: a headline is Inter at its type-scale size, whatever the brief showed. What the tokens can't give is listed for James, not improvised.
- Anything the tokens don't define (for example, a dark mode or a "live" color) isn't built until a token version defines it. Until then, the design tokens list interim treatments that use existing values.
- There are no provisional rules. A rule written anywhere else that adds to or differs from the tokens, this guide and the editorial style doesn't apply.
- **Review on GitHub comes after the level-set.** Until the site is consistent, Justin makes every change in the repo, and nothing waits on James's GitHub access. The build check is the lock in the meantime.
- The website enforces this in its build: a page with an off-brand font, color, size, radius or weight, undersized text, italic Source Code Pro, its own width or margins, or a header or footer that isn't the shared one doesn't deploy. Details: DESIGN-TOKENS-v16.3.md, Enforcement.

### Exceptions (v5.3)
- **Public pages follow every rule,** including preview pages and pages that aren't linked or indexed.
- **A page keeps an exception only if it's a co-branded project listed by name and path in the design tokens, or if it's password-protected.** Without one of those, it follows the rules.
- **A co-branded project** (today, *Nodes and Networks*) may use its own header, footer, typefaces and palette. Its words follow the editorial style, and the Atlas pages around it follow every rule. New co-branded projects are added only in a token version.
- **Registered infographics** have a narrower exception for how they behave (Section 5).

### Documents
DESIGN-TOKENS-v16.3.md, this guide and ATLAS-EDITORIAL-STYLE-v1.md are canonical, in `docs/design/` in the site repo. The tokens hold design values; the editorial style holds copy rules for editorial output; this guide is the full brand reference. Earlier versions are archived. Where any other document (a brief, a ledger, a README) disagrees, these three win.
