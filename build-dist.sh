#!/bin/sh
# Cloudflare Pages build: copy ONLY public site files into dist/ (output directory = dist).
# Default-deny: anything not listed here (docs, scripts, pipeline, snapshots, *.md, *.py,
# the master CSV, .claude, .beads, _deprecated, ...) is never published.
# To publish a new top-level folder or data file, add it below.
set -eu
# Brand check (DESIGN-TOKENS-v16.3.md § Enforcement): fail the deploy on any new font, size, weight or color violation.
# check_brand.py needs Python 3.7+. If the build image has none, skip loudly rather than block the deploy;
# the required GitHub brand-check status still enforces the rules on every pull request.
if command -v python3 >/dev/null 2>&1 && python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 7) else 1)'; then
  python3 scripts/check_brand.py || { echo "build-dist: brand check failed; see the list above and docs/design/DESIGN-TOKENS-v16.3.md" >&2; exit 1; }
else
  echo "build-dist: WARNING: python3 (3.7+) not found; BRAND CHECK SKIPPED. Set PYTHON_VERSION=3.11 in Cloudflare Pages, or choose build image v2/v3." >&2
fi

rm -rf dist
mkdir -p dist/assets/data dist/data dist/atlas-portal

# Pages and redirects
cp ./*.html _redirects _headers robots.txt wire.json favicon.ico apple-touch-icon.png dist/
cp -R .well-known partners watershed dist/   # lab/ is not copied: it holds only the health field finder (client work)

# /lab/: only the public page and the encrypted gated page. NEVER copy lab/ wholesale (lab/health-field-finder/ is client work).
mkdir -p dist/lab && cp lab/index.html dist/lab/
for d in lab/brief-*/; do [ -d "$d" ] && mkdir -p "dist/$d" && cp "$d"index.html "dist/$d"; [ -f "$d"payload.enc.json ] && cp "$d"payload.enc.json "dist/$d"; done

# Butterfly map (Nieman prediction figure): the page and its fallback PNG only. Source lives in graphics/ (never published); any embed/ folder stays out.
mkdir -p dist/protocols/butterfly
cp protocols/butterfly/index.html protocols/butterfly/fig1-butterfly-v5@2x.png dist/protocols/butterfly/

# Unlisted previews: page HTML only (no docx/csv/json/notes ever sit under preview/)
mkdir -p dist/preview
# Never published (source stays in the repo): the scoops draft (preview/draft-wm-hiq9khln/, readable text behind a client-side check)
# and the MIF/GIH health work (preview/health-landscape-9ecdeeab/ and lab/health-field-finder/, client work: unlisted is not private).
(cd preview && find . -name index.html ! -path './draft-wm-hiq9khln/*' ! -path './health-landscape-9ecdeeab/*' -exec sh -c 'mkdir -p "../dist/preview/$(dirname "$1")" && cp "$1" "../dist/preview/$1"' _ {} \;)
cp atlas-portal/*.html atlas-portal/script.js dist/atlas-portal/

# Nodes and Networks launch kit. This step never fails the site deploy.
# Preferred: build it here from nn/content/copy.md and stamp the pages "built on Cloudflare".
# Fallback: if Python is missing or too old (Pages build image v1) or the build fails, publish the committed copy in nn/built/
# (refreshed by ship.sh) and print a loud warning. The page source says which one is live: view source, first lines.
# preview/nn-launch-kit/explorer/ is the permanent ASU embed address and is published as committed. Only the retired explorer-named copy is dropped (_redirects forwards it).
rm -rf dist/preview/nn-launch-kit/explorer-named
NNTMP=$(mktemp -d)
if command -v python3 >/dev/null 2>&1 && python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 7) else 1)' && python3 nn/build.py --out "$NNTMP" --stamp "built on Cloudflare"; then
  cp -R "$NNTMP/nodes-and-networks" dist/
else
  echo "################################################################" >&2
  echo "build-dist: WARNING: the Nodes and Networks build did not run (Python 3.7+ missing or too old, or the build failed; see above)." >&2
  echo "build-dist: WARNING: publishing the COMMITTED FALLBACK COPY in nn/built/. Edits to nn/content/copy.md will NOT show until the build runs." >&2
  echo "################################################################" >&2
  if [ -d nn/built/nodes-and-networks ]; then
    rm -rf dist/nodes-and-networks; cp -R nn/built/nodes-and-networks dist/
    mkdir -p dist/nodes-and-networks/media && cp -R nn/media/. dist/nodes-and-networks/media/
  else
    echo "build-dist: WARNING: nn/built/ is missing too, so /nodes-and-networks/ is NOT published this deploy. Run sh ship.sh." >&2
  fi
fi
rm -rf "$NNTMP"

# Assets
cp -R assets/css assets/js assets/images assets/img dist/assets/

# Nodes and Networks interactive edition (unlisted until launch): assets and share images
cp -R assets/nn5 dist/assets/
for d in preview/*/og; do [ -d "$d" ] && mkdir -p "dist/$d" && cp "$d"/*.png "dist/$d/"; done

# ASU launch kit: permanent teaser files and the kaleidoscope chart's fallback image (the preview step above copies only index.html)
mkdir -p dist/preview/nn-launch-kit/media && cp preview/nn-launch-kit/media/teaser* dist/preview/nn-launch-kit/media/
[ -f preview/nn-launch-kit/figures/kaleidoscope/still.png ] && cp preview/nn-launch-kit/figures/kaleidoscope/still.png dist/preview/nn-launch-kit/figures/kaleidoscope/

# Data files that pages fetch
cp assets/data/creators-data.json assets/data/bluesky-creators.json assets/data/coops-data.json assets/data/site-stats.json assets/data/stats-nodes-and-networks.json assets/data/stats-cnti-indie-info-providers.json dist/assets/data/
cp data/chicago-pulse.json data/research.json data/social.json data/lab.json dist/data/
# pulse-latest.json exists only after an approved Pulse issue (written by pulse_v2_apply.py); the homepage Pulse module reads it when present.
[ -f data/pulse-latest.json ] && cp data/pulse-latest.json dist/data/ || true
# Research hub: poster images and logos per piece (assets/research/<slug>/)
cp -R assets/research dist/assets/
# Pulse: per-week post files fetched by pulse.html (written by pipelines/pulse/update_pulse.py)
cp -R assets/data/pulse dist/assets/data/
# Issue Lens index for /for-brands (written by scripts/build_lens_index.py, committed)
cp assets/data/lens-index.json dist/assets/data/

# Countries and cities for the homepage stat bar: computed from creators-data.json into the PUBLISHED copy of site-stats.json.
# If node is missing or the script fails, the keys are simply absent and the stat cells stay hidden (see index.html).
node scripts/geo-stats.js assets/data/creators-data.json dist/assets/data/site-stats.json || echo "build-dist: WARNING: geo stats not computed; homepage country and city cells stay hidden." >&2

# Generated counts: fill {{CREATOR_COUNT}} / {{COUNT_AS_OF}} / {{BLUESKY_COUNT}} from assets/data/site-stats.json
# (written by convert.js from creators-master.csv). Source pages keep the tokens; only dist/ is stamped.
STATS=assets/data/site-stats.json
COUNT=$(sed -n 's/.*"totalCreatorsLabel": *"\([^"]*\)".*/\1/p' "$STATS")
ASOF=$(sed -n 's/.*"asOfLabel": *"\([^"]*\)".*/\1/p' "$STATS")
BSKY=$(sed -n 's/.*"blueskyCountLabel": *"\([^"]*\)".*/\1/p' "$STATS")
[ -n "$COUNT" ] && [ -n "$ASOF" ] && [ -n "$BSKY" ] || { echo "build-dist: $STATS is missing totalCreatorsLabel/asOfLabel/blueskyCountLabel; run node convert.js" >&2; exit 1; }
find dist -name '*.html' -exec sed -i.bak -e "s/{{CREATOR_COUNT}}/$COUNT/g" -e "s/{{COUNT_AS_OF}}/$ASOF/g" -e "s/{{BLUESKY_COUNT}}/$BSKY/g" {} +
find dist -name '*.bak' -delete
if grep -rlE '\{\{(CREATOR_COUNT|COUNT_AS_OF|BLUESKY_COUNT)\}\}' dist; then echo "build-dist: unresolved count tokens above" >&2; exit 1; fi

# Preview builds only: Cloudflare Pages sets CF_PAGES_BRANCH. On any branch other than main, every page gets noindex, so a branch preview
# stays unlisted. The production build (branch main) and plain local builds never set it, so main cannot be affected even if this branch is merged.
if [ -n "${CF_PAGES_BRANCH:-}" ] && [ "$CF_PAGES_BRANCH" != "main" ]; then
  find dist -name '*.html' -exec sed -i.bak -e 's|<head\([^>]*\)>|<head\1><meta name="robots" content="noindex">|' {} +
  # pages with no <head> (working pages under nodes-and-networks/media): put the tag first
  find dist -name '*.html' | while read -r f; do grep -q 'name="robots" content="noindex"' "$f" || sed -i.bak '1s|^|<meta name="robots" content="noindex">|' "$f"; done
  find dist -name '*.bak' -delete
  echo "build-dist: preview build ($CF_PAGES_BRANCH): noindex added to every page" >&2
fi

find dist -name .DS_Store -delete
find dist -name .gitkeep -delete

# Publish only the file types the pages load (default-deny by extension; added 2026-11-20).
# nn/media is copied wholesale (build.py copy_tree), and it holds working files: briefs and ledgers (.md), harness scripts (.py),
# manifests (.csv, .log), caption sources (.srt), raw masters (.mov, .webm). None are referenced by any page, so none ship.
# To publish a new file type, add it here.
PRUNE_KEEP="-name *.html -o -name *.css -o -name *.js -o -name *.json -o -name *.png -o -name *.jpg -o -name *.jpeg -o -name *.gif -o -name *.svg -o -name *.webp -o -name *.avif -o -name *.mp4 -o -name *.woff2 -o -name *.ico -o -name *.vtt -o -name *.pdf -o -name robots.txt -o -name OFL-*.txt -o -name sitemap.xml -o -name _headers -o -name _redirects -o -name atproto-did"
set -f   # no globbing: the patterns above are for find, not the shell
PRUNED=$(find dist -type f ! \( $PRUNE_KEEP \) | wc -l | tr -d ' ')
find dist -type f ! \( $PRUNE_KEEP \) -delete
set +f
# Working JSON under the N&N media tree (render manifests, timelines); no page fetches it.
PRUNED_JSON=$(find dist/nodes-and-networks/media -type f -name '*.json' 2>/dev/null | wc -l | tr -d ' ')
find dist/nodes-and-networks/media -type f -name '*.json' -delete 2>/dev/null || true
find dist -type d -empty -delete
echo "build-dist: pruned $PRUNED files of non-page types and $PRUNED_JSON working JSON files from dist/" >&2
