# Copy flags for Justin

Report only. Nothing here has been changed. Justin decides each one.

## v4 line removed because it no longer applies

- **"Scroll the map sideways, or use the buttons below."** The v4 page showed this hint under the map on narrow screens,
  where the map was held at 700px and scrolled sideways. The v5 phone layout fits the screen and does not scroll sideways,
  so the line was dropped. No replacement text was written.

## RESOLVED (Dec. 8): caps on map labels. Decision: keep caps

The root labels (ARPANET, 1969 / TCP/IP, 1983), the stub labels (AP, 1846 / SCOTUS, 1879) and the zoom header are shown in
caps in the figure (Source Code Pro 500, Label/Tag style, per the type table). The words are unchanged, but how they look is:
`butterfly.json` keeps the original case and the caps are applied when the SVG is built. Axis years are digits, so unaffected.
Resolved: keep the caps. They are Source Code Pro Label/Tag style, which is all caps by rule.

## RESOLVED (Dec. 8): zoom panel, Dec. 10 tick. Decision: relabel to "Anthropic's deadline"

That is Anthropic's permissions deadline (Claude for Google Workspace), sitting in a strip of Google's dates under
"How a rule reaches your desk." The `agent` story never mentions Anthropic or Dec. 10, so readers will read it as Google's.
Resolved: the tick's second line was changed from "Or it breaks" to "Anthropic's deadline" (Justin approved) in `copy.md` and `butterfly.json`. The `agent` story body still does not mention Dec. 10 or Anthropic.

## Essay vs. graphic (fix in the Google Doc)

- **Emoji date.** The essay says Unicode set the emoji standard in April 2010. The graphic says October 2010 (Unicode 6.0).
- **ARPANET.** The essay says ARPANET was built "in the early 1960s". The graphic says 1969.
- **Five-bit code.** "The telegraph's five bit code was developed in the 1870s, so machines could carry abbreviations" blends
  Baudot's machine code with the Phillips Code shorthand. The graphic keeps them apart.

## Other things noticed in `copy.md` (not changed)

- **Double spaces.** `face.node1.label` is `:-)  1982` (two spaces) and `feed.story.body` has `And  “wherever` (two spaces).
  HTML collapses the second space in the story panel, so it only shows in the map label and the alt text. SVG text also
  collapses runs of spaces unless `xml:space` is set, so the figure shows a single space too.
- **Quote styles are mixed.** Straight apostrophes and quotes appear almost everywhere (It's, Post's, Gruber's, 'copy', 'wire.')
  and curly ones only around “wherever you get your podcasts”. Pick one.
- **The `copy` story still ends on the stylebook line** ("...as that format's stylebook gets written right now") now that the
  "Whose stylebook?" end note is gone from the map. The `#copy` deep link still works. The sentence is a fragment ("Which is a
  giant easter egg of an opening for the industry as...").
- **Page title has no site suffix.** Other Atlas pages use "Title | The Independent Journalism Atlas". The butterfly page
  title is the figure title alone, so no words were added. Adding the suffix is a one-line change if you want it.
- **Branch name vs. heading.** The orange branch is `agent` in links (`#agent`) but its story heading is "The door". Fine, just
  worth knowing when the essay links to it.
- **Sources are not tied to claims.** The story panel lists each branch's sources together, not per sentence, so the 2026
  claims in `copy` (Cloudflare markdown, Time's ads) and `agent` (Google dates) can't be traced to one source link. Worth a
  check before publication.

## Decision for Justin: the key's color words

The key now has a line sample before each entry (grey dotted, black, green, orange solid, neutral dashed), and the words are
unchanged: "Grey: journalism", "Black: someone else", "Green: anyone", "Orange: a platform", "Dashed: still being written".
The samples already show the colors, so the color names are now redundant. Chat suggested dropping them
("Journalism", "Someone else", "Anyone", "A platform", "Still being written"). That is a copy change, so it is not made.
Say the word and it is a change to `legend1` and `legend2` in `copy.md` plus a rebuild.
The middle dots between entries (" · ") are not drawn; the samples separate the entries.
