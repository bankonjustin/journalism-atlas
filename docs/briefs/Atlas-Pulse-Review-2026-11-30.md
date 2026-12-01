# Atlas Pulse Review — November 30, 2026

*Prepared for James Bareham, Creative Director · In response to Justin Bank's note on the Pulse v2 update · Reviewed against DESIGN-TOKENS-v16.2.md and ATLAS-BRAND-GUIDE-v5.2.md*

> **Status (November 30, 2026):** this review is the background to the v16.3 package. James settled every question raised below; the decisions are in DESIGN-TOKENS-v16.3.md, and the fixes are in Atlas-v16.3-Brief-2026-11.md, which replaces the earlier Pulse fix brief. Where this review says "Justin's call" or "for v17," see the addendum at the end for what v16.3 decided.

## How This Was Reviewed

- **Source:** the live page at journalismatlas.com/pulse (Pulse No. 13, Nov 23–29, 2026), saved from a browser on November 30 with its stylesheets and scripts (`variables.css`, `components.css`, `header.css`, `header.js`, `footer.js`, and the page's own `<style>` block).
- **Method:** rendered the saved page in Chromium with the brand fonts, at 1440px and 390px wide, and read the computed font, size, weight and color of every visible text run. Ran the page script to open the Politics panel and test the lens pills at rest, hover, selected and keyboard focus.
- **Limits:** this is the page as one visitor saw it. It wasn't checked against the repo or `brand-baseline.json`, and the share card's export (if there is one) wasn't visible on the page.

## Summary

The page is close. Justin's update keeps to the three typefaces, uses role variables for nearly every color, has no dark mode, and follows the Pulse card hierarchy for story titles. The five new patterns Justin flagged fall into three groups:

| Pattern | Ruling | Needs v17? |
|---|---|---|
| Lens pills | **Already covered.** v16.2 Interim Treatments says a tab strip is a row of secondary buttons. Rebuild them as `.btn--secondary` | Only if you want a permanent compact tab style |
| Evidence line | **Covered by role.** It's the story's lede: Inter Body, no Acid rule. The Acid left rule has to go now | Yes, if you want a callout or quote-bar component |
| Dark picks block | **Allowed.** A dark section is a container treatment, and its colors are correct. Fix sizes, and merge its two dark-surface classes | Yes: the card-on-dark variant |
| Share card | **Partly undefined.** v16.2 has no spec for social or export images. Fix the off-system weight, clipping and copy now | Yes: an export-surfaces section |
| Sizes between steps | **Not allowed.** 14, 15 and 18px map to scale steps by role | Yes: H4 and a phone scale |
| Dark mode | **No, anywhere, for now.** The page complies. The v17 dark-surface work is the groundwork for a future site dark mode | Later initiative |

Two problems need fixing before anything else:

1. **The "Brief your team on Politics" button is invisible.** In the paid-signal demo, it's black text on `#121212` (1.1:1). The section uses a second dark class, `.on-dark-soft`, which the shared button styles don't recognize, so the button renders in its light-surface colors.
2. **The shared site footer is at 9–10px,** in Source Code Pro 400. This isn't Pulse-specific: it's in `header.css` and affects every page. It breaks the type floor and the v16 footer spec.

## The Five Patterns

### 1. Lens pills (`.lens-tab`, in the beat panel)

**What it is:** three toggles ("Most active," "Breaking out," "Cited by peers") that switch the list below them. That's a tab strip.

**Measured:** Inter 600 at 13px; 36px tall; `border-radius: 100px`; rest outline `#c6c6c6`; selected state an Acid Green fill at rest; no hover state; focus ring Dark Olive (correct).

**Against v16.2:**
- Pills were retired in v15. Every rectangle is 6px.
- 36px is below the 44px touch target.
- Button text is Inter 600 at 15px, not 13px.
- The rest outline, `#c6c6c6`, is 1.7:1 on white, below the 3:1 minimum for UI. The secondary button outline is step 6, `#303030`.
- Acid Green means hover and press. A selected secondary button is a black fill with white text.
- Interim Treatments already covers this: "Tab strips: Secondary buttons, per Component States, with `aria-selected` as the Selected state." The shared `.btn--secondary` styles already handle `aria-pressed="true"`.

**Ruling:** rebuild the pills as secondary buttons. No new pattern is needed. In a 340px panel, three buttons will wrap to two rows, as the pills do now.

**For you (v17):** if a 44px button row feels too heavy for the panel, a compact tab style needs new values (height, size, padding), and those are yours to set. The interim treatment stays until then.

### 2. Evidence line (`.story-evidence`, on story cards)

**What it is:** the sentence under each story title: how many independents covered it, whether it was already running, and who was first. In role terms it's the card's lede.

**Measured:** Inter 400 at 15px, step 6, with a 3px Acid Green left border on a white card.

**Against v16.2:**
- Acid Green on a light surface is fill only, never a thin stroke (1.2:1 on white). As a resting decoration it also breaks "green means interaction."
- 15px is the button size, not a text size.
- Ledes are Inter (Typeface by Role). The size for reading text is Body, 16px.

**Ruling:** set it as Body (16px, 400, line height 1.6, `--color-text`) with no rule. The numbers carry the evidence; the green bar didn't add meaning.

**For you (v17):** the evidence line and the share card's quote both use a colored left bar. If you want a "callout" or "quote bar" component, v17 needs its stroke width and color per surface. Nothing in v16.2 gives a resting colored rule on a light surface.

**Also on the story card:**

| Element | Now | v16.2 role |
|---|---|---|
| Story title (`h3.story-label`) | 20/600 | H3. Correct |
| Lead piece title (`.story-lead h4`) | 20/700, heavier than the card title above it | Pulse card pattern: article title is H3, 20/600. **v16.2 defines no H4 size** (see v17 proposal) |
| Feed description (`.feed-text`), also-covered titles | 15px | Body, 16px |
| "Lead piece," "Also covered by" (`.eyebrow`) | Source Code Pro 12px | Eyebrows are Label, 13px |
| "Feed description, trimmed" (`.feed-src`) | Source Code Pro **400** | Source Code Pro is 500 only |
| Byline · date (`.meta`) | Tag, 12px | Correct (card meta line) |
| Formats line (`.story-mix`), bylines (`.rel-by`) | Small, 13px | Correct |

### 3. Dark picks block (`#picks`, "Worth your time")

**What it is:** a full-width `#121212` band with five outlined pick cards.

**Measured:** background `--color-surface-dark` (step 7). Titles are white, underlined, with an Acid Green hover. Meta and notes are step 3, at 11.0:1. Card outlines are step 5 (`--color-border-on-dark`).

**Against v16.2:**
- **Allowed.** A dark section is a container treatment ("feature treatments go on containers, never on cards"), and every color here is the correct dark-surface role. It isn't dark mode and it isn't section color coding.
- Pick titles are 18px/700, between H3 (20) and Body (16). Per the Pulse card pattern they're H3, 20/600.
- Pick notes (`.pick-why`) are 15px; Body is 16px.

**Ruling:** keep the block; fix the sizes. Two related issues:
- **Two dark-surface classes.** `#picks` uses `.on-dark`; the paid-signal demo uses `.on-dark-soft`. The shared component styles only know `.on-dark` and `[data-surface="dark"]`. That's why the demo's button is invisible, and why focus rings there are Dark Olive (3.5:1 on `#121212`) instead of Lime Green. Use one class.
- **Two card treatments on dark.** Picks uses outlined step-7 cards (which match v16.2's "cards on dark sections" role); the demo uses white cards on the dark band. Both use existing values, but "card consistency is absolute." Which one is the dark-surface card is a v17 decision.

### 4. Share card ("Built to travel")

**What it is:** a 1080×1080 square for Bluesky and LinkedIn, shown on the page at about half size with a CSS transform.

**Measured:** black background; Inter 700 at 96px, 400 at 38px and 34px; Source Code Pro at 26px and 24px, **weight 400**; Acid Green eyebrow and a 6px Acid Green quote bar.

**Against v16.2:**
- **Social and export images aren't defined.** The type scale is for the website; decks and social may use either gray scale, but no file sets type sizes for a 1080px canvas. The 96/38/34/26/24px sizes aren't violations as such; they're unspecified.
- Source Code Pro 400 is off-system everywhere. `.sq-eyebrow`, `.sq-by` and `.sq-foot` set no weight, and `footer.js` loads Source Code Pro 400, so it renders.
- An Acid Green eyebrow on black is allowed. The quote bar is decorative Acid, which v16.2 doesn't provide for on dark surfaces (only interaction and eyebrows). Section 6 allows one Acid emphasis per slide, but as a fill on light slides.
- **The footer line is clipped** at the bottom of the square: the text overflows 1080px.
- **The on-page preview breaks the type floor.** At half scale, the 24px labels render at about 12px; on a phone the frame is about 326px wide, so they render at about 7px.

**Ruling:** fix the weight, the clipping and the copy now (see the brief). How the card should look as a social asset (sizes, the quote bar, logo placement) needs a v17 export-surfaces section. The preview is Justin's call: show it as the exported image with full alt text, or hide it below a set width.

**Question for Justin:** how is the card exported and posted today? Nothing on the page downloads it.

### 5. Sizes between the token steps

v16 Enforcement item 4 already lists 14px and 15px as known, not yet checked, and due in the next update. On Pulse:

| Size | Where | Maps to |
|---|---|---|
| 14px | Field caption and count, panel lists, "Also this week" notes, demo card intros | **Small, 13px** (captions, notes, meta) |
| 15px | Evidence line, feed text, also-covered titles, pick notes, panel text, panel links | **Body, 16px** (reading text). 15px stays only for buttons |
| 18px/700 | Pick titles, "Also this week" names | **H3, 20/600** |
| 20px/700 | Panel title (`.field-panel h3`), lead piece title | **H3, 20/600** |
| 48px, 28px as literals | Masthead, section titles | Same sizes through `var(--text-display)` and `var(--text-h2)` |

**On phones:** `variables.css` steps the scale down at 768px and below (Display 40, H1 30, H2 24, H3 18). Those are off-scale sizes, and they contradict v16.2's interim rule that Display is 48px at every width. Pulse hard-codes its sizes, so it doesn't step down while other pages do. That's a site-wide fix, and a phone scale is a v17 decision.

## Dark Mode

**No, not on Pulse or anywhere else, until a token version defines it.** v16.1 removed Pulse's page-only dark mode, and v16.2 keeps the rule. This page complies: no `prefers-color-scheme` styles, no `color-scheme`, no toggle.

What Justin has built is something else: **dark sections** on a light site. Those are allowed, and they're where a future dark mode starts. Every component needs a defined dark-surface version (button, card, link, tag, focus, divider) before a site dark mode can work. Pulse shows that several are missing or inconsistent. The v17 proposal defines them, so the later dark-mode initiative builds on tested pieces.

## Other Findings

**Pulse page**
- **The panel close button** (`.fp-close`) is a custom 14px button with a step-3 outline. Use `.btn--secondary`.
- **Two styles for the same action.** "Brief your team on Politics" is a 15px Dark Olive link in the panel and a (broken) secondary button in the demo. A standalone link is an instruction link in v16.2 (Source Code Pro caps, ending in →) or a button. Justin chooses which.
- **The beat field** marks the selected cluster's dots with an Acid Green fill on the light page. Acid fill is allowed on light surfaces, but at dot size it's 1.2:1 and nearly invisible. The darker outline change does the work. Graphic strokes (1.5, 2.5 and 3px) aren't tokenized; that's a v17 graphics item, low priority.
- **Unused CSS:** `.ai-tag` (a pill), `.proto-banner`, `.wk`, `.bar`, `.axl`. Delete them so the build check isn't measuring dead code.

**Site-wide (found while auditing Pulse; Justin sequences these)**
- **The shared footer** (`header.css`, lines 382–392) sets column titles, copyright and legal links at 9px and the tagline at 10px, all in Source Code Pro 400. The v16 footer spec is: column titles Label 13px; links and tagline Inter 13px; copyright and legal links Tag 12px.
- **The footer tagline** reads "Independent journalism is moving. We're following it." The brand tagline is "The human infrastructure of trust, mapped." Which one belongs in the footer is your call; the spec names the brand tagline.
- **The footer copyright** says "© 2026 Independent Journalism Atlas." Legal and copyright lines use **TIJA LLC**.
- **The footer logo** is `Journalism_Atlas_wordmark_stacked_white.svg`. The spec names `Atlas_logo_lockup_stacked_wht_web.svg` (the old file is marked "superseded in footer use").
- **`footer.js` loads Source Code Pro 400** from Google Fonts on every page.
- **`variables.css`:** the phone overrides above. `--focus-ring-light` is Lime Green and `--focus-ring-dark` is Acid Green; both are wrong, though unused, since the real focus rule in `components.css` is correct. `--touch-target-min` is 48px (v16.2: 44px). `--space-3xl` is 64px; v16.2 sets 3xl at 96px.

**Why the build passed:** `check_brand.py` has gaps that let these through. `pill-radius` only catches 999px and 9999px, so 100px passes. `font-weight` only catches 800 and 900, so Source Code Pro 400 passes. There's no `font-scale` rule yet. Acid Green is only checked as a text color, not as a border on a light surface. The proposal lists the checks that close these gaps.

## Copy (Justin's call)

- **Card meta:** "Newsletter - Substack" uses a spaced hyphen; the v16.2 card meta pattern uses a middle dot: "Nov 24 · Newsletter · Substack."
- **Share card footer:** "Independent Journalism Atlas" should be "The Independent Journalism Atlas."
- **Share card quote:** the nested quotation marks should be single inside double: "…a 'dark money' pledge…"
- **Ranges:** "Nov 1–22" breaks across lines on the share card. Keep ranges together.
- **Panel dates:** "2026-11-28" in the panel; "Nov 28" everywhere else.
- **"Independents" as a noun** ("69 independents covered…"): this sits close to the rule that "independent" always precedes journalist or journalism. It's a voice question for you.
- **Beat names** ("Tech," "Finance/Economics") come from creators' beat tags, not the nine Tier 4 categories ("Technology," "Business & Finance"). That's fine while Pulse uses no category color. Beat colors on Pulse would need Ryan's mapping first.

## Addendum: Page Width, the Beat Field and the Home Page (November 30)

### Page width and alignment
Measured from the saved pages, rendered at a 1440px window and a 390px phone:

| Element | Left edge at 1440px | Left edge at 390px |
|---|---|---|
| "Research from the Atlas" strip | 32px | 16px |
| Header | 32px | 16px |
| Pulse sections | 152px | 32px |
| Home hero | 72px | 32px |
| Home sections (featured, Pulse digest, research, communities, database) | 40px | 40px |
| Home stat strip | 28px | 16px |
| Home credentials strip | centered (383px) | 41px |
| Footer | 40px | 20px |

**Cause:** three width systems. The header pads a 1440px container by 2rem; the footer pads by 40px; Pulse uses a 1200px column with 32px padding; home sections each set their own padding. James's screen grabs of the home page and the bottom of Pulse showed the same misalignment.

**Decided (v16.3):** one container for every page, 1440px wide at most, with 48px margins at 768px and wider and 16px below 768px. Backgrounds stay edge to edge. Card grids span the container; running text is capped at 680px.

### Phone header
On a real phone the search box and menu button move into the hamburger menu, so the header fits. The overflow in the scripted-off render was an artifact; there's no header bug.

### Beat field
**Decided (v16.3):** hovered and clicked clusters fill `#121212`, with Acid Green dots and white labels outlined in `#121212`. Hover and click look the same; a clicked cluster stays lit while others are hovered. Registered under the new infographic exception. This replaces the "dots hard to see" finding above.

### Earlier open items, as settled in v16.3
- **Lens pills:** secondary buttons (the interim tab-strip treatment stands).
- **Evidence line:** Body text, no bar.
- **Cards on dark:** step 7 with a step-5 outline; the demo's white cards convert.
- **H4:** no separate style; titles use H3, sub-sections use Label.
- **"Brief your team on…":** an instruction link in the panel and the demo.
- **Share card:** kept as shipped until v17, with Source Code Pro 500, no clipping, the full credit line, and a text version where the preview would be smaller than half size.
- **Footer line:** stays "Independent journalism is moving. We're following it." The copyright line names TIJA LLC.
- **"Independents" as a noun:** allowed in Pulse data lines only.
- **Phone and desktop menus:** one list; Partners moves to the footer.
- **Phone type sizes:** no step-down; headings are full size on phones.

### Home page audit
Rendered from the saved home page (same shared `header.js`, `footer.js`, `header.css`, `components.css` and `variables.css` as Pulse).

- **Off-brand font:** the page loads JetBrains Mono and uses it in 31 rules (labels, meta lines, tags, numerals).
- **Below the type floor:** text at 8px (hero beat filters, viz legend), 9px (17 rules: eyebrows, digest meta, research meta, partner label) and 10–11px.
- **Off-scale sizes:** a 56px headline and outro (Display is 48px), and 14px, 18px and 22px text.
- **Off-system grays:** 14 values (`#d4d4d8`, `#888`, `#1a1a1a`, `#666`, `#555`, `#e8e8eb`, `#b0b0b8`, `#1f1f1f`, `#0a0a0a`, `#aaa`, `#050505`, `#999`, `#1a1a2e`, `#bbb`).
- **Transparent text:** 17 rules at 22–75% white.
- **Green at rest:** "Moving." in Acid Green; Acid text and fills on featured beat tags and research badges; Dark Olive numerals in the stat strip and community cards.
- **Pills:** 100px radius on 8 rules, plus 1–16px radii elsewhere.
- **Tier 3 colors as tag text:** the hero beat filters (8px, colored outlines).
- **Copy:** spaced em dashes; an exact creator count without "about"; "Nov 30 · undefined" in the Pulse digest (missing publication).
- **Phone menu:** listed Submit, Partners and Contact, which the desktop nav didn't.

Every item is fixed by role in Atlas-v16.3-Brief-2026-11.md, Step 8.

## Next Steps

1. **James:** review the v16.3 package; send the outline to Justin.
2. **Justin:** go or no-go on v16.3. On go, run Atlas-v16.3-Brief-2026-11.md.
3. **James:** questions for the next major version are on Atlas-v17-Working-List-2026-11.md; none of them affect v16.3.
