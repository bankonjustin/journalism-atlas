# Putting the butterfly map on a journalismatlas.com page

`butterfly-v4.html` is one self-contained file. No external scripts, stylesheets,
fonts or images — the SVG is inline, the fallback PNG and both Space Mono weights
are embedded as data URIs. Drop it anywhere that serves static files.

## 1. Upload

Put the file at a stable path, e.g.

    https://journalismatlas.com/protocols/butterfly/index.html

Serve it with these headers:

    Content-Security-Policy: frame-ancestors 'self' https://journalismatlas.com https://www.journalismatlas.com https://www.niemanlab.org https://niemanlab.org
    Cache-Control: public, max-age=300

and **no** `X-Frame-Options` header — that one would block framing outright and
overrides the CSP line above in some browsers.

Add Nieman's domains now rather than later; it costs nothing and means the embed
works the moment they ask for it.

## 2. Embed it in a post

    <iframe
      src="https://journalismatlas.com/protocols/butterfly/"
      title="It's protocols all the way down — interactive map"
      loading="lazy"
      style="width:100%;border:0;height:900px"
      scrolling="no"></iframe>

## 3. Let it size itself (optional but better)

The page posts its height to the parent on load, on resize, and every time a
reader opens a branch. Listen for it:

    <script>
    window.addEventListener('message', function (e) {
      if (!e.data || e.data.type !== 'butterfly:height') return;
      if (e.origin !== 'https://journalismatlas.com') return;   // set to the host serving the iframe
      var f = document.querySelector('iframe[src*="butterfly"]');
      if (f) f.style.height = e.data.height + 'px';
    });
    </script>

Without this it still works — it just sits at whatever fixed height you set.

## 4. Deep links

Each branch has its own anchor, so you can point a reader straight at one:

    .../butterfly/#wire      the 1846 AP wire and the Phillips Code
    .../butterfly/#face      :-) 1982 to emoji
    .../butterfly/#crawler   robots.txt to AI crawlers
    .../butterfly/#feed      RSS
    .../butterfly/#copy      Markdown to llms.txt
    .../butterfly/#agent     MCP and the countdown

Useful in the essay itself: link "whose stylebook" to `#copy` and the Nov. 24 /
Dec. 10 sequence to `#agent`.

## 5. If WordPress strips the iframe

Use a Custom HTML block, not the visual editor. If the theme still strips it,
the fallback is the static PNG (`fig1-butterfly-v4@2x.png`) with the contents of
`fig1-butterfly-v4-alt.txt` as its alt attribute, linked to the interactive page.

## Rebuilding after a copy change

    python3 copydeck.py apply butterfly.json copy.md
    python3 build.py butterfly.json fig1-butterfly-v4.svg
    python3 render.py fig1-butterfly-v4.svg fig1-butterfly-v4@2x.png node_modules/@fontsource/space-mono/files
    python3 build_page.py butterfly.json fig1-butterfly-v4.svg fig1-butterfly-v4@2x.png butterfly-v4.html node_modules/@fontsource/space-mono/files

Run them in that order. The page bakes in the SVG and the PNG, so it has to be
built last or it ships the previous version of the map.
