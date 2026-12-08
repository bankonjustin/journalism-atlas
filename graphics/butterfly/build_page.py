#!/usr/bin/env python3
"""Build the Atlas page for the butterfly map: an on-system, public journalismatlas.com page.

  python3 build_page.py butterfly.json out_dir page_dir

Reads butterfly.json, builds both map layouts (desktop 640 canvas, phone 360 canvas) in "css" font mode so the
page's own CSS applies var(--font-*), and writes page_dir/index.html. The shared header.js and footer.js supply
the chrome and the fonts; this page loads no fonts and styles no dark mode.

UI words are carried over from the v4 page; the rest of the text is butterfly.json.
"""
import json, sys, re, pathlib
from html import escape
from build import build, build_phone, alt_text, key_items, key_line

src, out_dir, page_dir = sys.argv[1:4]
d = json.load(open(src))
m = d["meta"]
page_dir = pathlib.Path(page_dir); page_dir.mkdir(parents=True, exist_ok=True)

def prep(svg, n):
    svg = re.sub(r'(<svg[^>]*?)\swidth="[\d.]+"\sheight="[\d.]+"', r'\1', svg, count=1)
    svg = svg.replace('id="t"', f'id="bfT{n}"').replace('id="d"', f'id="bfD{n}"')
    return svg.replace('aria-labelledby="t d"', f'aria-labelledby="bfT{n} bfD{n}"')

dsvg = prep(build(d, "map", "css")[0], 1)
psvg = prep(build_phone(d, "map", "css")[0], 2)
alt = alt_text(d)

sections = [d["stub"]] + d["branches"]
stories = {s["id"]: {"h": s["story"]["h"], "b": s["story"]["b"], "l": s["story"].get("l", [])} for s in sections}

def btn_label(s):
    for n in s["nodes"]:
        if n.get("short"): return n["short"]
        if n.get("label"): return n["label"]
    return s["story"]["h"]

buttons = "".join(
    f'<button type="button" class="btn btn--secondary" aria-pressed="false" data-story="{s["id"]}">{escape(btn_label(s))}</button>'
    for s in sections)

seen, src_links = set(), []
for s in sections:
    for nm, url in s["story"].get("l", []):
        if nm not in seen:
            seen.add(nm)
            src_links.append(f'<a class="link-body" href="{escape(url)}" target="_blank" rel="noopener">{escape(nm)}</a>')
sources = "Sources: " + "; ".join(src_links) + "."
key = "".join(
    f'<li><svg width="24" height="12" viewBox="0 0 24 12" aria-hidden="true" focusable="false">{key_line(kind, 0, 24, 6)}</svg><span>{escape(t)}</span></li>'
    for kind, t in key_items(d))

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(m["title"])}</title>
<meta name="description" content="{escape(m["subtitle"])}">
<meta name="claude:search" content="An interactive branching timeline of protocol decisions and what they grew into, from the 1846 Associated Press wire through ARPANET, robots.txt, RSS, Markdown and MCP. Readers click or tab to a branch to read its story and sources in a panel below the map. A reported graphic for a Nieman Lab essay on protocols and journalism; also called the butterfly map.">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="stylesheet" href="/assets/css/variables.css">
<link rel="stylesheet" href="/assets/css/components.css">
<style>
  body {{ margin: 0; background: var(--color-surface); color: var(--color-text); font-family: var(--font-primary); font-size: var(--text-body); line-height: 1.6; }}
  .bf-page {{ padding-block: var(--space-2xl); }}
  .bf-page h1 {{ margin: 0 0 var(--space-sm); font-family: var(--font-heading); font-size: var(--text-h2); font-weight: 700; line-height: 1.25; color: var(--color-heading); }}
  .bf-dek {{ margin: 0 0 var(--space-md); max-width: var(--measure-text); color: var(--color-text-secondary); }}
  .bf-key {{ display: flex; flex-wrap: wrap; gap: var(--space-sm) 20px; margin: 0 0 var(--space-lg); padding: 0; list-style: none; font-size: var(--text-small); font-weight: 400; line-height: 1.5; color: var(--color-text); }}
  .bf-key li {{ display: inline-flex; align-items: center; gap: var(--space-sm); }}
  .bf-key svg {{ display: block; flex: none; }}
  .bf {{ max-width: var(--measure-text); }}
  .bf-map svg {{ display: block; width: 100%; height: auto; }}
  .bf-map text {{ font-family: var(--font-primary); }}
  .bf-map text.m {{ font-family: var(--font-mono); font-weight: 500; }}
  .bf-p {{ display: none; }}
  @media (max-width: 671px) {{
    .bf-d {{ display: none; }}
    .bf-p {{ display: block; max-width: 440px; }}
  }}
  .bf-map .branch {{ cursor: pointer; }}
  .bf-map .branch .hit {{ pointer-events: all; }}
  .bf-map .branch:hover .hit, .bf-map .branch:focus-visible .hit {{ fill: rgba(206, 255, 0, 0.18); }}
  .bf-map .branch.on .hit {{ fill: rgba(206, 255, 0, 0.3); }}
  .bf-map .branch:focus-visible {{ outline: 2px solid var(--color-focus-on-light); outline-offset: 2px; }}
  .bf-buttons {{ scroll-margin-top: 96px; display: flex; flex-wrap: wrap; gap: var(--space-sm); margin-top: var(--space-lg); }}
  .bf-buttons .btn:focus-visible {{ outline: 2px solid var(--color-focus-on-light); outline-offset: 2px; }}
  .bf-story {{ margin-top: var(--space-lg); padding: var(--space-lg); background: var(--color-surface); border: 1px solid var(--color-border); border-radius: 6px; min-height: 160px; }}
  .bf-story h3 {{ margin: 0 0 var(--space-sm); font-family: var(--font-heading); font-size: var(--text-h3); font-weight: 600; line-height: 1.3; color: var(--color-heading); }}
  .bf-story p {{ margin: 0 0 var(--space-md); }}
  .bf-story .bf-src {{ margin: 0; font-size: var(--text-small); line-height: 1.5; }}
  .bf-notes {{ margin-top: var(--space-xl); font-size: var(--text-small); line-height: 1.5; color: var(--color-text-secondary); }}
  .bf-notes p {{ margin: 0 0 var(--space-sm); }}
  .bf-notes .bf-sources {{ margin-top: var(--space-md); }}
  .bf-fallback {{ display: block; width: 100%; height: auto; }}
</style>
<link rel="stylesheet" href="/assets/css/header.css">
</head>
<body>
<script src="/assets/js/header.js"></script>

<main class="bf-page">
<div class="container">
  <h1>{escape(m["title"])}</h1>
  <p class="bf-dek">{escape(m["subtitle"])}</p>
  <ul class="bf-key">{key}</ul>

  <div class="bf">
    <div class="bf-map" id="bf-map">
      <div class="bf-d">{dsvg}</div>
      <div class="bf-p">{psvg}</div>
    </div>

    <div class="bf-buttons" role="group" aria-label="Choose a branch">{buttons}</div>

    <div class="bf-story" id="bf-story" role="region" aria-live="polite" aria-label="Branch story">
      <h3>Pick a branch</h3>
      <p>Each line is one protocol decision. Select it on the map, or press a button above. Keyboard: tab to a branch and press Enter.</p>
    </div>

    <noscript>
      <p class="bf-notes">The interactive version needs JavaScript. Here is the same map as a static image.</p>
      <a href="fig1-butterfly-v5@2x.png"><img class="bf-fallback" alt="{escape(alt)}" src="fig1-butterfly-v5@2x.png"></a>
    </noscript>

    <div class="bf-notes">
      <p class="bf-sources">{sources}</p>
      <p>{escape(m["credit"])}</p>
    </div>
  </div>
</div>
</main>

<script src="/assets/js/footer.js"></script>
<script>
(function () {{
  var S = {json.dumps(stories, ensure_ascii=False)};
  var box = document.getElementById('bf-story');
  function esc(s) {{ var e = document.createElement('div'); e.textContent = s; return e.innerHTML; }}
  function postHeight() {{
    try {{ parent.postMessage({{ type: 'butterfly:height', height: document.documentElement.scrollHeight }}, '*'); }} catch (e) {{}}
  }}
  function clear() {{
    document.querySelectorAll('.branch.on').forEach(function (n) {{ n.classList.remove('on'); }});
    document.querySelectorAll('.bf-buttons .btn').forEach(function (c) {{ c.classList.remove('is-selected'); c.setAttribute('aria-pressed', 'false'); }});
  }}
  // Bring the buttons and the story into view together when the story is off-screen (a click on a tall map, or a permalink).
  // Aligns the buttons' top under the sticky header, so the pressed button and its story are both visible.
  function reveal_(instant) {{
    var r = box.getBoundingClientRect();
    if (r.top >= 80 && r.bottom <= window.innerHeight - 8) return;
    var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    document.querySelector('.bf-buttons').scrollIntoView({{ block: 'start', behavior: (calm || instant) ? 'auto' : 'smooth' }});
  }}
  function show(id, reveal) {{
    var s = S[id]; if (!s) return;
    clear();
    document.querySelectorAll('.branch[data-story="' + id + '"]').forEach(function (g) {{ g.classList.add('on'); }});
    var c = document.querySelector('.bf-buttons .btn[data-story="' + id + '"]'); if (c) {{ c.classList.add('is-selected'); c.setAttribute('aria-pressed', 'true'); }}   // components.js mirrors .is-selected onto aria-pressed
    var links = (s.l || []).map(function (p) {{
      return '<a class="link-body" href="' + esc(p[1]) + '" target="_blank" rel="noopener">' + esc(p[0]) + '</a>';
    }}).join(' · ');
    box.innerHTML = '<h3>' + esc(s.h) + '</h3><p>' + esc(s.b) + '</p>' + (links ? '<p class="bf-src">' + links + '</p>' : '');
    if (history.replaceState) history.replaceState(null, '', '#' + id);
    if (reveal) {{ reveal_(); }}
    postHeight();
  }}
  document.querySelectorAll('.branch').forEach(function (g) {{
    g.addEventListener('click', function () {{ show(g.getAttribute('data-story'), true); }});
    g.addEventListener('keydown', function (e) {{
      if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); show(g.getAttribute('data-story'), true); }}
    }});
  }});
  document.querySelectorAll('.bf-buttons .btn').forEach(function (c) {{
    c.addEventListener('click', function () {{ show(c.getAttribute('data-story'), true); }});
  }});
  function fromHash(reveal) {{ var h = (location.hash || '').replace('#', ''); if (h && S[h]) show(h, reveal); }}
  window.addEventListener('hashchange', function () {{ fromHash(true); }});
  fromHash(false);
  window.addEventListener('resize', postHeight);
  window.addEventListener('load', function () {{
    postHeight();
    if (S[(location.hash || '').replace('#', '')]) setTimeout(function () {{ reveal_(true); }}, 0);   // after the browser's own scroll restore
  }});
  postHeight();
}})();
</script>
</body>
</html>
"""
(page_dir / "index.html").write_text(html)
print(f"wrote {page_dir/'index.html'} ({len(html)/1024:.0f} KB)")
