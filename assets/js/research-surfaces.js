/* Research surfaces (homepage, /for-brands), fed by data/research.json through assets/js/research-data.js.
   [data-now-publishing]  up to three featured live entries, lead card larger (hidden until there is material)
   [data-home-research]   the latest four live entries; the static cards inside stay as the no-JS fallback
   [data-research-list]   /for-brands "Research" list: the latest five live entries, then an "All research" link
   Nothing is invented: a failed load leaves the static markup untouched. */
(function () {
  'use strict';
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function exhibit(p) {
    var e = p.exhibit && p.exhibit.src ? p.exhibit : (p.hero_image && p.hero_image.src ? p.hero_image : null);
    var u = e && window.AtlasResearch.safeUrl(e.src);
    return u ? { src: u, alt: e.alt || '' } : null;
  }
  function meta(p) { return [p.venue && p.venue !== 'Atlas' ? p.venue : '', window.AtlasResearch.fmtDate(p.date)].filter(Boolean).join(' · '); }
  function link(p, cls) {
    var url = window.AtlasResearch.safeUrl(p.url);
    if (!url || !p.link_label) return null;
    var a = el('a', cls, p.link_label + ' →');
    a.href = url;
    if (p.external) { a.target = '_blank'; a.rel = 'noopener noreferrer'; }
    return a;
  }
  function card(p, big) {
    var c = el('article', 'rh-card' + (big ? ' rh-card--lead' : '')), ex = exhibit(p);
    if (ex) { var i = el('img', 'rh-card-img'); i.src = ex.src; i.alt = ex.alt; i.decoding = 'async'; i.loading = 'lazy'; c.appendChild(i); }
    c.appendChild(el('p', 'rh-meta', meta(p)));
    c.appendChild(el('h3', 'rh-card-t', p.title));
    var b = p.finding || p.dek; if (b) c.appendChild(el('p', 'rh-card-b', b));
    var a = link(p, big ? 'btn btn--primary' : 'link-instruction'); if (a) c.appendChild(a);
    return c;
  }
  /* One entry: the lead alone, full width. Two: lead and second side by side, filling the row. Three: the lead full width, the other two filling the row below. */
  function band(host, pieces) {
    var feats = window.AtlasResearch.featured(pieces, 3);
    if (!feats.length) return;
    var inn = el('div', 'rh-in');
    inn.appendChild(el('p', 'rh-eyebrow', 'Now publishing'));
    if (feats.length === 2) {
      var row = el('div', 'rh-grid rh-grid--fill');
      row.appendChild(card(feats[0], true)); row.appendChild(card(feats[1], false));
      inn.appendChild(row);
    } else {
      var lead = feats[0], ex = exhibit(lead);
      var wrap = el('div', 'rh-feat' + (ex ? ' rh-feat--img' : ''));
      if (ex) { var i = el('img', 'rh-feat-img'); i.src = ex.src; i.alt = ex.alt; i.decoding = 'async'; wrap.appendChild(i); }
      var t = el('div');
      t.appendChild(el('p', 'rh-meta', meta(lead)));
      t.appendChild(el('h2', 'rh-feat-t', lead.title));
      var line = lead.finding || lead.dek;
      if (line) t.appendChild(el('p', 'rh-feat-b', line));
      var act = el('div', 'rh-feat-act'), l = link(lead, 'btn btn--primary');
      if (l) act.appendChild(l);
      t.appendChild(act); wrap.appendChild(t); inn.appendChild(wrap);
      if (feats.length > 1) {
        var grid = el('div', 'rh-grid rh-grid--fill');
        feats.slice(1).forEach(function (p) { grid.appendChild(card(p, false)); });
        inn.appendChild(grid);
      }
    }
    host.appendChild(inn); host.hidden = false;
  }
  function module(host, pieces) {
    var list = window.AtlasResearch.latest(pieces, 4);
    if (!list.length) return;
    host.textContent = '';
    list.forEach(function (p) {
      var ex = exhibit(p), card = el('div', 'research-card');
      var h = el('div', 'research-card-header' + (ex ? ' research-card-header--photo' : ''));
      if (ex) { h.style.backgroundImage = 'url("' + ex.src + '")'; h.appendChild(el('div', 'research-card-photo-overlay')); }
      else h.appendChild(el('span', 'research-card-title-text', p.title));
      card.appendChild(h);
      var body = el('div', 'research-card-body');
      body.appendChild(el('div', 'research-card-status', meta(p)));
      if (ex) body.appendChild(el('p', 'research-card-title-body', p.title));
      var d = p.finding || p.dek; if (d) body.appendChild(el('p', 'research-card-desc', d));
      var a = link(p, 'research-card-link link-instruction'); if (a) body.appendChild(a);
      card.appendChild(body); host.appendChild(card);
    });
  }
  function list(host, pieces) {
    var rows = window.AtlasResearch.latest(pieces, 5);
    if (!rows.length) return;
    host.textContent = '';
    rows.forEach(function (p) {
      var li = el('li'), a = link(p, ''), url = window.AtlasResearch.safeUrl(p.url);
      if (!url) return;
      a = el('a', null, p.title); a.href = url;
      if (p.external) { a.rel = 'noopener'; }
      li.appendChild(a);
      if (p.venue && p.venue !== 'Atlas') li.appendChild(document.createTextNode(', ' + p.venue));
      host.appendChild(li);
    });
    var all = el('li'), aa = el('a', null, 'All research'); aa.href = '/research'; all.appendChild(aa); host.appendChild(all);
  }
  function init() {
    var b = document.querySelector('[data-now-publishing]'), m = document.querySelector('[data-home-research]'), u = document.querySelector('[data-research-list]');
    if ((!b && !m && !u) || !window.AtlasResearch) return;
    window.AtlasResearch.load().then(function (r) {
      if (b) band(b, r.pieces);
      if (m) module(m, r.pieces);
      if (u) list(u, r.pieces);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
