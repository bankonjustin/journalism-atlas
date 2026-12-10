/* Atlas Labs piece footer. One include for every Atlas-hosted live piece.
   Markup:  <div data-lab-footer data-slug="watershed"></div>
   Load research-data.js first, then this file (both deferred), plus /assets/css/research-hub.css.
   Three links: the journalists in the piece (/search), more from Atlas Labs (/research + the next two entries in the same thread),
   this week in Pulse. Renders nothing it cannot back: with no data the three static links still render. */
(function () {
  'use strict';
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function a(href, text, cls) { var n = el('a', cls || 'link-instruction', text); n.href = href; return n; }

  function render(host, more, beatName) {
    var inn = el('div', 'rh-in');
    var grid = el('div', 'rh-grid rh-grid--3');

    var c1 = el('div', 'rh-card');
    c1.appendChild(el('h2', 'rh-card-t', 'The journalists in this piece are in the Atlas'));
    c1.appendChild(a('/search', 'Search the Atlas →'));
    grid.appendChild(c1);

    var c2 = el('div', 'rh-card');
    c2.appendChild(el('h2', 'rh-card-t', 'More from Atlas Labs'));
    if (more.length) {
      var ul = el('ul', 'lab-footer-list');
      more.forEach(function (p) {
        var url = window.AtlasResearch.safeUrl(p.url);
        if (!url) return;
        var li = el('li'), l = a(url, p.title, 'lab-footer-link');
        if (p.external) { l.target = '_blank'; l.rel = 'noopener noreferrer'; }
        li.appendChild(l); ul.appendChild(li);
      });
      if (ul.children.length) c2.appendChild(ul);
    }
    c2.appendChild(a('/research', 'All research →'));
    grid.appendChild(c2);

    var c3 = el('div', 'rh-card');
    c3.appendChild(el('h2', 'rh-card-t', 'This week in Pulse'));
    c3.appendChild(a('/pulse.html', 'Open Pulse →'));
    grid.appendChild(c3);

    inn.appendChild(grid);
    var br = el('div'); grid.appendChild(br);
    host.textContent = '';
    host.className = 'rh-sec lab-footer';
    host.appendChild(inn);
    if (window.AtlasBridge) window.AtlasBridge.mount(br, true);
    /* This week in the piece's closest Pulse beat (research.json pulse_beat). If the beat isn't in the reviewed file, the plain Pulse card stays. */
    if (beatName && window.AtlasPulse) {
      var pb = el('div');
      window.AtlasPulse.mount(pb, 'beat', beatName).then(function (ok) { if (ok && c3.parentNode) c3.parentNode.replaceChild(pb, c3); });
    }
  }

  function init() {
    var host = document.querySelector('[data-lab-footer]');
    if (!host) return;
    var slug = host.getAttribute('data-slug') || '';
    if (!window.AtlasResearch) { render(host, [], ''); return; }
    window.AtlasResearch.load().then(function (r) {
      var me = null; r.pieces.forEach(function (p) { if (p.slug === slug) me = p; });
      render(host, window.AtlasResearch.thread(r.pieces, slug).slice(0, 2), me && me.pulse_beat);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
