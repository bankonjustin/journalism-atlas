ATLAS-V163-PASS1-DOCS-GUARDRAILS-BRIEF v1.0
For: Claude Code, on Justin's Mac
Start from: `~/Developer/atlas/journalism-atlas`. Also needs write access to `~/Developer/atlas/journalism-atlas-private`.
From: Justin, scoped in Claude Chat
Date: Mon Nov 30, 2026 (evening)
Follows: ATLAS-V163-PREFLIGHT-BRIEF-v1.0 and its report at `~/Downloads/V163-PREFLIGHT-REPORT-2026-11-30.md`
Implements: Step 1 and part of Step 9 of Atlas-v16.3-Brief-2026-11.md (James Bareham, Nov 30 2026)

Changelog
* v1.0 (2026-11-30): first version. Pass 1 of four. Docs, session rules, and the new build rules in measuring mode. No visual change to any page.

0. What this is
The first of four passes. Nothing visible changes. When this is done: v16.3 and v5.3 are the canonical docs in the repo, every session-rules file agrees with them, the nine new build rules exist and measure the site, and the build is still green. Mode: get to the end. Don't stop to ask. Log every call you make in `DECISIONS-MADE-V163.md` at the repo root (create it). Keep rough edges visible and labeled.

1. Established facts (from the preflight)
Both repos are clean; the package is at `~/Downloads/Atlas-v16.3-Package`. There is no root `DESIGN-TOKENS.md`; the current canonical pointer is `docs/design/DESIGN-TOKENS-v16.2.md`. Neither `proposed/v16.2-package/` nor `proposed/v16.3-package/` exists in either repo. `CLAUDE.md` already retires pills, allows weight 600, and points at v16.2; its real contradictions with v16.3 are five: the black header option (line 88), the dot on beat tags, the Inter 500 "interim" wording, the exceptions list, and the "phone Display size" interim. `brand-baseline.json` is a flat file -> rule -> count dict, so new rules can start at current counts. 61 files outside the seven the brief fixes carry violations under the new rules; 36 public pages don't load both `header.js` and `footer.js`. `--touch-target-min` does not appear in the tokens' CSS blocks. `header.css` line 1 imports JetBrains Mono, which reaches all 44 pages that link it. `experiments/pulse-v2/work/gen_public.py` line 7 calls `.group(0)` on a regex match for the 768px media block, and generates the live `pulse.html`.

2. Assumptions to verify in Step 0
`build-dist.sh` runs `scripts/check_brand.py` and a failure stops the deploy. `docs/design/archive/` exists, or can be created without colliding. `ATLAS-EDITORIAL-STYLE-v1.md` is present and unchanged by v16.3. Nothing outside `gen_public.py` regenerates `pulse.html`.

3. Step 0: verify (a blocking report)
One table: each fact and assumption above as confirmed / differs / not found. Plus the current `check_brand.py` rule list and how rules are registered, quoted; the current `brand-baseline.json` top-level shape, quoted; a per-file count of JetBrains Mono declarations (not the import) across the repo. Stop after Step 0 only if `check_brand.py` or `brand-baseline.json` is structured differently than above.

4. Tasks
Task 1: file the canonical documents. Copy `DESIGN-TOKENS-v16.3.md` and `ATLAS-BRAND-GUIDE-v5.3.md` from the package, without edits, into `docs/design/`. `git mv` the v16.2 tokens and v5.2 guide into `docs/design/archive/`. Add `Atlas-v16.3-Brief-2026-11.md` and `Atlas-Pulse-Review-2026-11-30.md` to `docs/briefs/`. Add this brief and the preflight brief to `docs/briefs/`. Confirm `ATLAS-EDITORIAL-STYLE-v1.md` is unchanged; don't touch it. Run the reference sweep (`grep -rn "v16\.2\|v5\.2" ...` excluding `docs/design/archive/`) and repoint references that mean "the current canonical file"; leave historical mentions alone; list every change.

Task 2: make the session rules agree with v16.3. Fix the five real contradictions in `CLAUDE.md` (and the same statements in `WORKFLOW.md`, `docs/design/CLAUDE-DESIGN-RULES.md`, `README.md`): (1) black header retired; the header is white on every page; no `data-header-theme`. (2) beat tags carry no dot for now. (3) Inter 500 is not used in new code; existing uses sit in the baseline until the level-set. (4) exceptions: every public page, previews included, follows every rule; an exception survives only for a co-branded project named by path (today Nodes and Networks) or a page password-protected at deploy; name the Google Form mock-up's conditional status. (5) no phone Display step-down; headings are full size at every width. Bring `CLAUDE-DESIGN-RULES.md` up to v16.3, restating only: the container, one header and footer, the exceptions rule, the infographic register, cards on dark, no H4 style, standalone links, beat tags without dots. Add to `CLAUDE.md` a short "Pulse is generated" note.

Task 3: de-brittle the Pulse generator (private repo). Make the `vars_mobile` match in `gen_public.py` optional: if the block isn't found, carry on with an empty string and log a clear line. Change nothing else; don't change output. Prove it: regenerate `pulse.html` to a scratch path before and after the edit and confirm both match the live file byte for byte. Then simulate pass 2 on a copy of `variables.css` with the media block removed; confirm the generator completes and reports the missing block; report the diff that would produce in `pulse.html`. Revert the copy; change nothing real.

Task 4: add the nine rules to `check_brand.py`, in measuring mode: `font-load`, `font-scale`, `weight-by-family`, `radius` (replacing `pill-radius`), `acid-on-light`, `surface-class`, `container`, `shared-chrome`, `var-drift`, per Step 9 of the v16.3 brief. Every new rule starts at its current count in `brand-baseline.json` for every file, including the seven; nothing goes to zero in this pass. The real rules go in properly; where approximating, say so in a comment and in the report. `var-drift` compares resolved values; `--touch-target-min` is added as a named extra check against the tokens' prose value (44px), and the report flags that the tokens file should carry it in a CSS block in v16.4. Exempt paths: the Nodes and Networks paths; the Google Form mock-up stays exempt for now, flagged conditional in `DECISIONS-MADE-V163.md`. The 36 `shared-chrome` pages all baseline; don't touch them. Then run `build-dist.sh` (or `check_brand.py` as the build invokes it) and confirm it passes; if it doesn't, fix the baseline, not the pages.

Task 5: write `docs/briefs/V163-WORKING-INVENTORY.md`, one section each: (1) JetBrains Mono: the `header.css` import plus every file that declares the family, with counts, and which pages would change if the import were removed today; (2) `--space-3xl`: every use; (3) the 768px heading block: every page that visibly depends on it and what changes; (4) preview and draft pages: path, whether anything in the repo gates it, what the new rules flag; name `preview/draft-wm-hiq9khln/index.html` as the Farhi piece; (5) `shared-chrome` failures grouped by why; (6) the seven files' older violations per file per existing rule.

5. Decisions to surface, not make
Append to `DECISIONS-MADE-V163.md` under "For Justin", with a recommendation and the cost each way: (1) in pass 3, does "zero for every rule" on the seven files mean the nine new rules only, or also their older violations (`index.html` 262, `header.css` 18)? (2) the Farhi draft: gate it, let pass 2 change it, or exclude it until it ships; (3) password-protect `/atlas-portal/` before deploy, or drop its Roboto exception; (4) remove the `header.css` JetBrains import in pass 2 or pass 3.

6. Stop conditions
The repo isn't where it should be; `check_brand.py` or the baseline is structured so the above can't work; a secret appears in a file that would ship (cut it, list it, continue); or something would require pushing, deploying, or contacting anyone. Everything else: decide, log it, keep going. Don't run between 3 and 5 AM ET Monday.

7. Never
No commit, no push, no deploy. No visual change to any page. No edits to `variables.css`, `components.css`, `header.js`, `footer.js`, `header.css`, the home page or `pulse.html`. Don't hand-edit `pulse.html` ever. Don't touch the Vertical Natives, Mandarin map, or Chayka handoff files. Don't start Steps 2 to 8 of the v16.3 brief.

8. Report
Three sentences on the outcome. Then: what moved and what it's pointing at now; the five `CLAUDE.md` fixes as a before/after table; the generator proof from Task 3; the new rules with their baseline counts, biggest files first; confirmation the build passes; and the four decisions for Justin. The commit paths at the end, with the usual "check the diff" warning. No step-by-step recap.

*Filed in the repo from the brief as given in chat, lightly condensed.*
