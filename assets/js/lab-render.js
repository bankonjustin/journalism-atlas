/* /lab/ renderer. Content comes from data/lab.json (public view) or, on the gated page, from the decrypted payload.
   No copy lives in this file except UI labels. Draft strings render only when opts.gated is true, with a DRAFT marker.
   Everything is built with textContent; links are limited to same-site paths and https. */
(function () {
  'use strict';
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null && text !== '') n.textContent = text; return n; }
  function safe(u) { return typeof u === 'string' && (/^\/(?!\/)/.test(u) || /^https:\/\//.test(u)) ? u : ''; }
  function draftTag() { return el('span', 'lab-draft', 'Draft'); }
  function withDraft(node, isDraft, gated) { if (gated && isDraft) { node.appendChild(document.createTextNode(' ')); node.appendChild(draftTag()); } return node; }
  function sec(cls, labelId) { var s = el('section', 'rh-sec ' + cls); if (labelId) s.setAttribute('aria-labelledby', labelId); var i = el('div', 'rh-in'); s.appendChild(i); return { s: s, i: i }; }
  function dateLabel(d) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d || ''); if (!m) return d || ''; return new Date(Date.UTC(+m[1], +m[2] - 1, +m[3])).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' }); }

  function render(root, data, opts) {
    opts = opts || {};
    var gated = !!opts.gated, priv = opts.priv || null;
    /* Gated page: empty and draft fields are hidden. DRAFT markers show only with ?review=1 (Justin's editing view). */
    var review = gated && /[?&]review=1(&|$)/.test(location.search);
    function ok(isDraft) { return !isDraft || review; }
    var privBy = {}; if (priv) priv.cases.forEach(function (c) { privBy[c.slug] = c; });
    var ctas = data.ctas || [];
    root.textContent = '';

    /* 1 head */
    var head = sec('lab-head');
    head.i.appendChild(el('p', 'rh-eyebrow', 'Atlas Labs'));
    var intro = data.intro && data.intro.text && ok(data.intro.draft) ? data.intro : null;
    var h1 = el('h1', 'lab-h1', intro ? intro.text : (ctas[0] ? ctas[0].label : 'Atlas Labs'));
    if (intro) withDraft(h1, intro.draft, review);
    head.i.appendChild(h1);
    if (review) head.i.appendChild(el('p', 'rh-meta', 'Review view. Includes every case, scope and pricing. Do not forward.'));
    root.appendChild(head.s);

    /* 2 offers */
    if ((data.offers || []).length) {
      var o = sec('', 'lab-offers-h');
      o.i.appendChild(el('h2', 'rh-h2', 'What we do')).id = 'lab-offers-h';
      var g = el('div', 'rh-grid rh-grid--4');
      data.offers.forEach(function (x) {
        var c = el('div', 'rh-card'); c.appendChild(el('h3', 'rh-card-t', x.name));
        if (ok(x.draft) && (x.line || review)) { var p = el('p', 'rh-card-b', x.line || ''); withDraft(p, x.draft, review); c.appendChild(p); }
        g.appendChild(c);
      });
      o.i.appendChild(g); root.appendChild(o.s);
    }

    /* pricing note (gated only) */
    if (gated && priv && priv.pricing_note && priv.pricing_note.text && ok(priv.pricing_note.draft)) {
      var pn = sec('', 'lab-price-h');
      pn.i.appendChild(el('h2', 'rh-h2', 'How we price')).id = 'lab-price-h';
      var pp = el('p', 'rh-card-b', priv.pricing_note.text); withDraft(pp, priv.pricing_note.draft, review);
      pn.i.appendChild(pp); root.appendChild(pn.s);
    }

    /* 3 selected work */
    if ((data.cases || []).length) {
      var w = sec('', 'lab-work-h');
      w.i.appendChild(el('h2', 'rh-h2', 'Selected work')).id = 'lab-work-h';
      var cg = el('div', 'rh-grid rh-grid--3');
      data.cases.forEach(function (x) {
        var c = el('div', 'rh-card');
        var meta = [x.year, x.type].filter(Boolean).join(' · ');
        var m = el('p', 'rh-meta', meta);
        if (review && x.public === false) { m.appendChild(document.createTextNode(meta ? ' · ' : '')); m.appendChild(el('span', 'lab-draft', 'Not public')); }
        if (meta || (review && x.public === false)) c.appendChild(m);
        c.appendChild(el('h3', 'rh-card-t', x.client));
        if (ok(x.draft) && (x.what_we_did || review)) { var b = el('p', 'rh-card-b', x.what_we_did || ''); withDraft(b, x.draft, review); c.appendChild(b); }
        if (x.outcome) c.appendChild(el('p', 'rh-card-b', x.outcome));
        if (gated) {
          var pc = privBy[x.slug];
          if (pc) {
            var dl = el('dl', 'lab-priv');
            [['Scope', pc.scope], ['Hours', pc.hours], ['Price band', pc.price_band]].forEach(function (r) {
              var shown = r[1] && ok(pc.draft);
              if (!shown && !review) return;
              dl.appendChild(el('dt', null, r[0]));
              var dd = el('dd', null, shown ? r[1] : '\u2014'); withDraft(dd, pc.draft || !r[1], review); dl.appendChild(dd);
            });
            if (dl.children.length) c.appendChild(dl);
          }
        }
        var u = safe(x.link);
        if (u) { var a = el('a', 'link-instruction', 'Read more →'); a.href = u; c.appendChild(a); }
        cg.appendChild(c);
      });
      w.i.appendChild(cg); root.appendChild(w.s);
    }

    /* 4 press */
    var rc = (data.receipts || []).filter(function (r) { return safe(r.url); });
    if (rc.length) {
      var r = sec('', 'lab-press-h');
      r.i.appendChild(el('h2', 'rh-h2', 'In the press')).id = 'lab-press-h';
      var rg = el('div', 'rh-grid rh-grid--3');
      rc.forEach(function (x) {
        var c = el('div', 'rh-card');
        c.appendChild(el('p', 'rh-meta', [x.outlet, dateLabel(x.date)].filter(Boolean).join(' · ')));
        c.appendChild(el('h3', 'rh-card-t', x.title));
        var a = el('a', 'link-instruction', 'Read the piece →'); a.href = safe(x.url); a.target = '_blank'; a.rel = 'noopener noreferrer'; c.appendChild(a);
        rg.appendChild(c);
      });
      r.i.appendChild(rg); root.appendChild(r.s);
    }

    /* 5 CTAs on dark */
    if (ctas.length) {
      var d = sec('on-dark', 'lab-cta-h');
      d.i.appendChild(el('h2', 'rh-h2', 'Start a conversation')).id = 'lab-cta-h';
      var dg = el('div', 'rh-grid');
      ctas.forEach(function (x, n) {
        var c = el('div', 'rh-card');
        if (x.audience) c.appendChild(el('p', 'rh-meta', x.audience));
        var a = el('a', 'btn ' + (n === 0 ? 'btn--primary' : 'btn--secondary'), x.label); a.href = safe(x.href) || '#'; a.style.alignSelf = 'flex-start';
        c.appendChild(a); dg.appendChild(c);
      });
      d.i.appendChild(dg); root.appendChild(d.s);
    }
  }
  window.AtlasLab = { render: render };
})();
