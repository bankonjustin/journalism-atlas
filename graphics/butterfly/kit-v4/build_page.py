#!/usr/bin/env python3
"""Build the self-contained interactive page from butterfly.json + the built SVG.

  python3 build_page.py butterfly.json fig1-butterfly-v4.svg fig1-butterfly-v4@2x.png butterfly-v4.html [font_dir]

One HTML file: no external scripts, stylesheets, fonts or images.
"""
import json, sys, base64, pathlib, re
from html import escape

src, svg_path, png_path, out = sys.argv[1:5]
font_dir = pathlib.Path(sys.argv[5]) if len(sys.argv) > 5 else None

d = json.load(open(src))
m = d["meta"]
svg = pathlib.Path(svg_path).read_text()
# the page scales the svg itself
svg = re.sub(r'<svg([^>]*?)\swidth="\d+"\sheight="\d+"', r'<svg\1', svg, count=1)
svg = svg.replace('id="t"', 'id="bfT"').replace('id="d"', 'id="bfD"')
svg = svg.replace('aria-labelledby="t d"', 'aria-labelledby="bfT bfD"')
png_b64 = base64.b64encode(pathlib.Path(png_path).read_bytes()).decode()
alt = pathlib.Path(svg_path.rsplit(".", 1)[0] + "-alt.txt").read_text().strip()

faces = ""
if font_dir:
    for w in (400, 700):
        f = font_dir / f"space-mono-latin-{w}-normal.woff2"
        if f.exists():
            b = base64.b64encode(f.read_bytes()).decode()
            faces += ("@font-face{font-family:'Space Mono';font-style:normal;font-weight:%d;"
                      "font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}" % (w, b))

sections = [d["stub"]] + d["branches"]
stories = {s["id"]: {"h": s["story"]["h"], "b": s["story"]["b"], "l": s["story"].get("l", [])}
           for s in sections}

def chip_label(s):
    for n in s["nodes"]:
        if n.get("short"): return n["short"]
        if n.get("label"): return n["label"]
    return s["story"]["h"]

chips = "".join(
    f'<button type="button" class="chip" data-story="{s["id"]}">{escape(chip_label(s))}</button>'
    for s in sections)


html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(m["title"])} — the butterfly map</title>
<meta name="description" content="{escape(m["subtitle"])}">
<meta name="claude:search" content="An interactive branching timeline of protocol decisions and what they grew into, from the 1846 Associated Press wire through ARPANET, robots.txt, RSS, Markdown and MCP. Readers click or tab to a branch to read its story and sources in a panel below the map. A reported graphic for a Nieman Lab essay on protocols and journalism; also called the butterfly map.">
<!-- Self-contained: no external scripts, stylesheets, fonts or images.
     To let another site frame this page, serve it with:
       Content-Security-Policy: frame-ancestors 'self' https://journalismatlas.com https://www.journalismatlas.com https://www.niemanlab.org https://niemanlab.org
     and no X-Frame-Options header. The page posts its height to the parent.
     Built from butterfly.json {m["version"]} ({m["updated"]}). -->
<style>
{faces}
*,*::before,*::after{{box-sizing:border-box}}
:root{{--bg:#f3f4f1;--paper:#fff;--ink:#16181a;--muted:#5f645e;--rule:#d9ddd5;--accent:#3d7000;--hot:#d9541a;
--sans:"DM Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
--mono:"Space Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root{{--bg:#121412;--paper:#1a1d1a;--ink:#e8ebe4;--muted:#9aa196;--rule:#2d322c;--accent:#a8d63a;--hot:#ff8a4c;color-scheme:dark}}}}
html,body{{margin:0}}
body{{background:var(--bg);color:var(--ink);font:16px/1.55 var(--sans);-webkit-text-size-adjust:100%}}
.wrap{{max-width:900px;margin:0 auto;padding:20px 16px 28px}}
header{{display:grid;gap:6px;margin-bottom:14px}}
.eyebrow{{font:700 11px/1.2 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--accent)}}
.vh{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
h1{{margin:0;font:700 clamp(22px,4.4vw,30px)/1.12 var(--sans);letter-spacing:-.01em;text-wrap:balance}}
.dek{{margin:0;color:var(--muted);max-width:62ch}}
.mapbox{{background:#fff;border:1px solid var(--rule);border-radius:4px;padding:8px;overflow-x:auto;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch}}
.mapbox svg{{display:block;width:100%;height:auto;min-width:700px}}
.scrollhint{{display:none;margin:6px 2px 0;font:11px/1.4 var(--mono);color:var(--muted)}}
@media (max-width:759px){{.scrollhint{{display:block}}}}
.branch{{cursor:pointer}}
.branch .hit{{pointer-events:all}}
.branch:hover .hit,.branch:focus-visible .hit{{fill:rgba(61,112,0,.06)}}
.branch:focus-visible{{outline:2px solid var(--accent);outline-offset:2px}}
.branch.on .hit{{fill:rgba(61,112,0,.1)}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 0}}
.chip{{font:600 12px/1 var(--sans);padding:7px 10px;border:1px solid var(--rule);border-radius:999px;background:var(--paper);color:var(--ink);cursor:pointer}}
.chip:hover{{border-color:var(--accent)}}
.chip[aria-pressed=true]{{background:var(--accent);border-color:var(--accent);color:#fff}}
@media (prefers-color-scheme:dark){{.chip[aria-pressed=true]{{color:#121412}}}}
.story{{margin-top:14px;background:var(--paper);border:1px solid var(--rule);border-radius:4px;padding:16px 18px;min-height:150px}}
.story h2{{margin:0 0 6px;font:700 17px/1.25 var(--sans)}}
.story p{{margin:0 0 10px;max-width:68ch}}
.story .src{{font:11px/1.5 var(--mono);color:var(--muted)}}
.story .src a{{color:inherit}}
.legend{{margin:14px 0 0;padding:0;list-style:none;font:12px/1.6 var(--sans);color:var(--muted)}}
.fallback{{display:block;width:100%;height:auto}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <p class="eyebrow">Interactive</p>
  <h1 class="vh">{escape(m["title"])}</h1>
  <p class="dek">Pick a branch for its story and sources.</p>
</header>

<div class="mapbox" id="mapbox">{svg}</div>
<p class="scrollhint">Scroll the map sideways, or use the buttons below.</p>

<div class="chips" role="group" aria-label="Choose a branch">{chips}</div>

<div class="story" id="story" role="region" aria-live="polite" aria-label="Branch story">
  <h2>Pick a branch</h2>
  <p>Each line is one protocol decision. Select it on the map, or press a button above. Keyboard: tab to a branch and press Enter.</p>
</div>

<noscript>
  <p class="src" style="margin-top:12px">The interactive version needs JavaScript. Here is the same map as a static image.</p>
  <img class="fallback" alt="{escape(alt)}" src="data:image/png;base64,{png_b64}">
</noscript>
</div>
<script>
(function(){{
var S = {json.dumps(stories, ensure_ascii=False)};
var box = document.getElementById('story');
function esc(s){{var e=document.createElement('div');e.textContent=s;return e.innerHTML}}
function postHeight(){{
  try{{ parent.postMessage({{type:'butterfly:height', height:document.documentElement.scrollHeight}}, '*'); }}catch(e){{}}
}}
function clear(){{
  document.querySelectorAll('.branch.on').forEach(function(n){{n.classList.remove('on')}});
  document.querySelectorAll('.chip').forEach(function(c){{c.setAttribute('aria-pressed','false')}});
}}
function show(id){{
  var s = S[id]; if(!s) return;
  clear();
  var g = document.querySelector('.branch[data-story="'+id+'"]'); if(g) g.classList.add('on');
  var c = document.querySelector('.chip[data-story="'+id+'"]'); if(c) c.setAttribute('aria-pressed','true');
  var links = (s.l||[]).map(function(p){{
    return '<a href="'+esc(p[1])+'" target="_blank" rel="noopener">'+esc(p[0])+'</a>';
  }}).join(' · ');
  box.innerHTML = '<h2>'+esc(s.h)+'</h2><p>'+esc(s.b)+'</p>'+(links?'<p class="src">'+links+'</p>':'');
  if(history.replaceState) history.replaceState(null,'','#'+id);
  postHeight();
}}
document.querySelectorAll('.branch').forEach(function(g){{
  g.addEventListener('click', function(){{show(g.getAttribute('data-story'))}});
  g.addEventListener('keydown', function(e){{
    if(e.key==='Enter'||e.key===' '){{e.preventDefault();show(g.getAttribute('data-story'))}}
  }});
}});
document.querySelectorAll('.chip').forEach(function(c){{
  c.setAttribute('aria-pressed','false');
  c.addEventListener('click', function(){{show(c.getAttribute('data-story'))}});
}});
var h = (location.hash||'').replace('#','');
if(h && S[h]) show(h);
window.addEventListener('resize', postHeight);
window.addEventListener('load', postHeight);
postHeight();
}})();
</script>
</body>
</html>
"""
pathlib.Path(out).write_text(html)
print(f"wrote {out} ({len(html)/1024:.0f} KB), {len(stories)} stories, fonts embedded: {bool(faces)}")
