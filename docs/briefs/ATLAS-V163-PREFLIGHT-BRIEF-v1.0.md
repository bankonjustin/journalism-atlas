ATLAS-V163-PREFLIGHT-BRIEF v1.0
For: Claude Code, on Justin's Mac
Start from: `~/Developer/atlas/journalism-atlas` (the production site repo). Also needs read access to `~/Developer/atlas/journalism-atlas-private`.
From: Justin, scoped in Claude Chat
Date: Mon Nov 30, 2026 (evening). Justin talks with James the morning of Tue Dec 1.
Package under review: DESIGN-TOKENS-v16.3.md, ATLAS-BRAND-GUIDE-v5.3.md, Atlas-v16.3-Brief-2026-11.md, Atlas-Pulse-Review-2026-11-30.md (James Bareham, Nov 30 2026).

Changelog

* v1.0 (2026-11-30): first version. Read-only preflight ahead of the v16.3 go/no-go.

0. What this is
This brief changes nothing. No edits, no commits, no deploys, no new files inside either repo. Its only output is a report plus one scratch file in `~/Downloads/`.
James wrote the v16.3 package from saved copies of two live pages. He could not see the repo, the Pulse pipeline, or the deploy surface. The package is internally consistent and its developer brief is specific and implementable. The question is not whether it is good, it is which of its assumptions hold against what is actually on disk. Justin decides go or no-go after reading your report.
Answer the questions below in order. Where the answer is "the brief assumes X, the repo has Y," say so plainly and give the path and line. Do not fix anything. Do not reconcile anything silently: flag it.

1. Established facts (trust these)

* Both Atlas repos are single clones under `~/Developer/atlas/`. All schedulers point there.
* Justin pushes via GitHub Desktop. Code does not push.
* `scripts/check_brand.py` runs inside `build-dist.sh`; a failure stops the Cloudflare deploy.
* A launchd job `com.atlas.pulse.weekly` runs Mondays 5:00 AM ET via `spidering/core/pulse_weekly_run.sh`. W48 was approved Nov 30.
* The Pulse v2 prototype was built in `experiments/pulse-v2/` in the private repo and shipped for W48.

2. Assumptions to verify (this is the job)

Q1. Where does the Pulse page actually come from? (highest priority)
The brief's Step 7 says to find the Pulse page by searching for `function renderPanel(` and to edit its `<style>` block and script in place. If that file is generated rather than authored, every Step 7 fix is reverted the next time the weekly job runs. Determine and report: (1) every file containing `function renderPanel(`, in both repos; (2) whether that file is written, templated, or copied by anything in the pipeline (`pipelines/pulse/update_pulse.py`, `pulse_v2.py`, `pulse_digest.py`, `pulse_canonical.py`, `refresh_pulse.sh`, `spidering/core/pulse_weekly_run.sh` and anything else that writes HTML), with the writing line; (3) if generated, where the source of truth for its markup and CSS lives and whether it is in the public repo, the private repo, or both; (4) whether the public page and the `experiments/pulse-v2/` version have diverged, and which is live at journalismatlas.com/pulse; (5) the exact answer to: if Step 7's edits are applied where Step 7 says to apply them, do they survive the next weekly run? Yes, no, or "only for these parts."

Q2. What do the new check_brand.py rules flag site-wide?
The brief adds eight rules plus a stricter radius rule. Do not write them into `scripts/check_brand.py`. Write a throwaway scanner at `~/Downloads/v163-scan.py` that approximates each rule read-only, and report a count per rule per file, biggest first. Rules: `font-load`, `font-scale`, `weight-by-family`, `radius` (allow only 0, 6px, `6px 6px 0 0`, 50%), `acid-on-light`, `surface-class`, `container`, `shared-chrome`, `var-drift`. Answer: how many files outside the seven the brief fixes (Pulse, home, `header.css`, `header.js`, `footer.js`, `variables.css`, `components.css`) would gain violations; which pages fail `shared-chrome`; which pages fail `container` hardest; whether the ratchet is workable as written, quoting the structure of `brand-baseline.json`.

Q3. The exceptions rule versus live preview pages
v16.3 says preview pages are public pages, and an exception survives only for the named co-branded paths or for pages password-protected at deploy. Report every preview, draft or unlisted page served from the production repo (including the Farhi/local-scoops piece, anything under `preview/`, the Chayka Front Door if served from this repo, and any `/atlas-portal/` content); whether each is password-protected today (check `_headers`, `_redirects`, any Access config, any `wrangler` config, and say where you cannot tell from the repo alone); whether `/atlas-portal/google-form-template.html` is gated; which would fail the build under the new rules. Name the Farhi piece's path and state whether a v16.3 deploy, as written, would block or alter it. Justin is sending it to a Poynter editor this week.

Q4. variables.css and the `--space-3xl` move
(1) Diff `assets/css/variables.css` against the CSS blocks in DESIGN-TOKENS-v16.3.md: every variable whose value differs, with both values. (2) Count and list every use of `--space-3xl` across CSS and HTML, grouped by file, with the selector; flag fixed-height or tightly-fitted contexts. (3) Confirm whether the `@media (max-width: 768px)` block that steps down `--text-display`, `--text-h1`, `--text-h2`, `--text-h3` exists as the brief describes, and list every page that visibly depends on it.

Q5. CLAUDE.md and the session rules contradict v16.3
Root `CLAUDE.md` is believed to tell every Code session: pills/tags are 100px radius; weights are 400/500/700 only and 600 is forbidden; the token source of truth is a root `DESIGN-TOKENS.md`. v16.3 bans 100px radius outright, uses weight 600 throughout, and names `docs/design/DESIGN-TOKENS-v16.3.md` as canonical. Report every line in `CLAUDE.md`, `WORKFLOW.md`, `docs/design/CLAUDE-DESIGN-RULES.md` and `README.md` that states a design value contradicted by v16.3; which design-token files exist in the repo today and where; what `docs/design/` and `docs/briefs/` contain now; whether `proposed/v16.2-package/` and `proposed/v16.3-package/` exist.

Q6. Selector reality check on the two pages
For the home page and the Pulse page, confirm that the selectors the brief names actually exist as named (Steps 7.5, 7.7, 8.2, 8.3 and 8.4); report misses only. Confirm whether the home page loads JetBrains Mono from a Google Fonts link as described, and whether `footer.js` loads Source Code Pro 400 as described.

Q7. The paid-signal CTA destination
Step 7.8 turns an invisible button into a live link: `/for-brands?issue=<beat>`. Report whether `/for-brands` exists, whether it reads an `issue` query parameter today, and what it does with an unknown value. If it ignores the parameter, say so.

3. Stop conditions
Stop and report if: either repo is not where it should be; the working tree has uncommitted changes you would otherwise disturb; or answering a question would require editing, running the pipeline, or hitting the network beyond a local read. Do not run between 3 and 5 AM ET Monday (the Pulse weekly job).

4. Never
No edits, no `git add`, no commit, no push, no deploy. No new files in either repo; the only file created is `~/Downloads/v163-scan.py`, plus the report. Don't modify `scripts/check_brand.py` or `scripts/brand-baseline.json`. Don't touch the Vertical Natives, Mandarin map, or Chayka handoff files. Don't start implementing any part of Atlas-v16.3-Brief-2026-11.md.

5. Report
Write it to `~/Downloads/V163-PREFLIGHT-REPORT-2026-11-30.md` and also summarize in chat. Lead with a decision table: one row per question Q1 to Q7, with a verdict of `holds`, `differs`, or `can't tell from the repo`, and a one-line consequence for the go/no-go. Then, in this order: blockers (Q1 first); sequencing consequences; decisions for Justin; the detail behind each question. No step-by-step recap of what you ran.

*Filed in the repo from the brief as given in chat; abridged to the questions, rules and report format. The full scoping text lives with the Claude Chat conversation.*
