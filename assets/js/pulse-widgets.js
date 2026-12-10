/* Pulse widgets: one module, three sizes, all reading /data/pulse-latest.json (written only from an issue with reviewed_by set).
   Markup:  <div data-pulse-widget="hero"></div>
            <div data-pulse-widget="strip"></div>
            <div data-pulse-widget="beat" data-beat="Local"></div>
   Cluster lines: <a data-pulse-beat="Politics">  (adds "N creators active this week" when the beat is in the file).
   If the file is missing or not reviewed, nothing renders and the host stays hidden.
   The bubble view is the field code from pulse.html (gen_public.py output), parameterized by container instead of fixed ids. */
(function () {
  'use strict';
  var D3_SRC = 'https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js';
  var D3_SRI = 'sha384-CjloA8y00+1SDAUkjs099PVfnY2KmDC2BZnws9kh8D/lX1s46w6EPhpXdqMfjK6i';
  var FULL = '/pulse.html';
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

  var fmtN = function (n) { return Number(n).toLocaleString('en-US'); };
  var plural = function (n, one, many) { return fmtN(n) + ' ' + (n === 1 ? one : many); };
  var fmtD = function (d) { var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(String(d || '')); return m ? MON[Number(m[2]) - 1] + ' ' + Number(m[3]) : String(d || ''); };
  function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;'); }
  function ext(u, t) { return '<a href="' + esc(u) + '" target="_blank" rel="noopener noreferrer">' + esc(t) + '</a>'; }

  function css() {
    if (document.querySelector('link[href$="pulse-widgets.css"]')) return;
    var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/assets/css/pulse-widgets.css';
    document.head.appendChild(l);
  }

  var dataP = null;
  function load() {
    if (!dataP) dataP = fetch('/data/pulse-latest.json', { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      return d && d.reviewed_by && d.beats && d.beats.length ? d : null;
    }).catch(function () { return null; });
    return dataP;
  }
  function find(d, name) {
    var b = null; d.beats.forEach(function (x) { if (x.name === name) b = x; });
    if (b) return { beat: b };
    var m = null; ((d.more && d.more.beats) || []).forEach(function (x) { if (x[0] === name) m = x; });
    return m ? { more: { name: m[0], creators: m[1], pieces: m[2] } } : null;
  }
  function beatHref(b) { return b && b.slug ? FULL + '#beat-' + b.slug : FULL; }
  function issueLine(d) { return 'Pulse · No. ' + d.issue + ' · ' + d.week_label; }
  function head(d) { return fmtN(d.creators) + ' creators in the Atlas published ' + fmtN(d.pieces) + ' pieces this week.'; }

  /* ── strip ── */
  function strip(host, d) {
    var items = (d.top_stories || []).slice(0, 3).map(function (s) {
      return '<li>' + ext(s.url, s.title) + '<span class="pw-n">' + plural(s.independents, 'independent', 'independents') + '</span></li>';
    }).join('');
    host.className = 'pw pw--strip pw-card';
    host.innerHTML = '<p class="pw-eyebrow">This week</p><p class="pw-issue">' + esc(issueLine(d)) + '</p>' +
      '<p class="pw-head">' + esc(head(d)) + '</p>' + (items ? '<ul class="pw-stories">' + items + '</ul>' : '') +
      '<a class="link-instruction" href="' + FULL + '">Full Pulse →</a>';
  }

  /* ── beat ── */
  function beatBox(host, d, name) {
    var f = find(d, name); if (!f) return false;
    var b = f.beat || f.more, so = f.beat && f.beat.one_piece, fb = f.beat && f.beat.fallback_piece;
    host.className = 'pw pw--beat pw-card';
    host.innerHTML = '<p class="pw-issue">' + esc(issueLine(d)) + '</p>' +
      '<p class="pw-head">This week in ' + esc(name) + ': ' + plural(b.creators, 'creator', 'creators') + ', ' + plural(b.pieces, 'piece', 'pieces') + '.</p>' +
      (so ? '<p class="pw-one"><span class="pw-sub">One piece to read</span>' + ext(so.url, so.title) + '<span class="pw-by">' + esc(so.author) + ' · ' + esc(fmtD(so.date)) + '</span></p>' : '') +
      (!so && fb ? '<p class="pw-one"><span class="pw-sub">' + esc(fb.label) + '</span>' + ext(fb.url, fb.title) + '<span class="pw-by">' + esc(fb.author) + ' · ' + esc(fmtD(fb.date)) + '</span></p>' : '') +
      '<a class="link-instruction" href="' + beatHref(f.beat) + '">See ' + esc(name) + ' in Pulse →</a>';
    return true;
  }

  /* ── hero: the bubble view ── */
  function d3Ready() {
    return new Promise(function (resolve, reject) {
      if (window.d3) return resolve();
      var s = document.querySelector('script[data-pw-d3]');
      if (!s) { s = document.createElement('script'); s.src = D3_SRC; s.integrity = D3_SRI; s.crossOrigin = 'anonymous'; s.setAttribute('data-pw-d3', '1'); document.head.appendChild(s); }
      s.addEventListener('load', function () { resolve(); });
      s.addEventListener('error', function () { reject(new Error('d3')); });
      setTimeout(function () { window.d3 ? resolve() : reject(new Error('d3 timeout')); }, 10000);
    });
  }

  function hero(host, d) {
    var reduce = function () { return window.matchMedia('(prefers-reduced-motion: reduce)').matches; };
    var tab = 'most_active', pinned = -2, hover = -2, cur = -2;
    var TABS = [['most_active', 'Most active'], ['breaking_out', 'Breaking out'], ['cited_by_peers', 'Cited by peers']];

    host.className = 'pw pw--hero';
    host.innerHTML = '<p class="pw-eyebrow">' + esc(issueLine(d)) + '</p><h2 class="pw-h" id="pw-h">' + esc(head(d)) + '</h2>' +
      '<div class="pw-wrap"><div class="pw-stage" role="group" aria-labelledby="pw-h"></div>' +
      '<div class="pw-panel" aria-live="polite"><p class="pw-hint">Hover or select a group to see its beat: creators, pieces, who published most, and one piece to read.</p></div>' +
      '<div class="pw-tip" hidden></div></div>' +
      '<a class="link-instruction pw-full" href="' + FULL + '">Full Pulse →</a>';
    var stage = host.querySelector('.pw-stage'), panel = host.querySelector('.pw-panel'), wrap = host.querySelector('.pw-wrap'), tip = host.querySelector('.pw-tip');
    var hint = panel.innerHTML;

    function groups() {
      var g = d.beats.map(function (b, i) { return { ix: i, label: b.name, count: fmtN(b.creators), creators: b.dots.map(function (x) { return { n: x[0], p: x[1] }; }) }; });
      g.push({ ix: -1, label: fmtN(d.more.beat_count) + ' more beats', count: '', creators: (d.more.dots || []).map(function (x) { return { n: x[0], p: x[1] }; }) });
      return g.filter(function (x) { return x.creators.length; });
    }
    function labelLines(label) {
      if (label.length <= 11) return [label];
      var best = -1;
      for (var i = 1; i < label.length - 1; i++) if (label[i] === ' ' || label[i - 1] === '/') { if (best < 0 || Math.abs(i - label.length / 2) < Math.abs(best - label.length / 2)) best = i; }
      return best < 0 ? [label] : [label.slice(0, best).trim(), label.slice(best).trim()];
    }
    function labelBox(g) {
      var L = labelLines(g.label), w = Math.max.apply(null, L.map(function (s) { return s.length; }).concat([g.count.length])) * 7.1, h = (L.length + (g.count ? 1 : 0)) * 14;
      g.lines = L; g.minPx = Math.sqrt((w / 2) * (w / 2) + (h / 2) * (h / 2)) + 5;
    }
    function layout(W, H) {
      var gs = groups();
      gs.forEach(function (g) {
        var kids = g.creators.map(function (c) { return { n: c.n, p: c.p, r: Math.sqrt(c.p) + 0.35 }; });
        d3.packSiblings(kids);
        var enc = d3.packEnclose(kids);
        g.kids = kids.map(function (k) { return { n: k.n, p: k.p, x: k.x - enc.x, y: k.y - enc.y }; });
        g.R0 = enc.r + 1.4; g.R = g.R0; labelBox(g);
      });
      var GAP = 1.6, wide = W / H, m = 6, s = 1, nodes;
      function extent() { return [d3.min(nodes, function (n) { return n.x - n.r; }), d3.max(nodes, function (n) { return n.x + n.r; }), d3.min(nodes, function (n) { return n.y - n.r; }), d3.max(nodes, function (n) { return n.y + n.r; })]; }
      function place(e) { var ox = (W - (e[1] - e[0]) * s) / 2 - e[0] * s, oy = (H - (e[3] - e[2]) * s) / 2 - e[2] * s; nodes.forEach(function (n) { n.g.cx = n.x * s + ox; n.g.cy = n.y * s + oy; n.g.s = s; }); }
      for (var pass = 0; pass < 4; pass++) {
        nodes = gs.map(function (g) { return { g: g, r: g.R + GAP }; });
        d3.packSiblings(nodes);
        var sim = d3.forceSimulation(nodes).stop().force('x', d3.forceX(0).strength(0.05)).force('y', d3.forceY(0).strength(0.05 * wide * wide)).force('c', d3.forceCollide(function (n) { return n.r; }).iterations(4));
        for (var i = 0; i < 300; i++) sim.tick();
        var e = extent();
        s = Math.min((W - 2 * m) / (e[1] - e[0]), (H - 2 * m) / (e[3] - e[2]));
        var grew = false;
        gs.forEach(function (g) { var need = g.minPx / s; if (need > g.R + 0.01) { g.R = need; grew = true; } });
        if (!grew) { place(e); return gs; }
      }
      place(extent()); return gs;
    }

    function render() {
      var W = Math.max(300, Math.round(stage.clientWidth));
      var H = W >= 640 ? Math.round(W * 0.62) : Math.round(W * 1.05);
      var gs = layout(W, H), NS = 'http://www.w3.org/2000/svg';
      function mk(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
      stage.innerHTML = '';
      var svg = mk('svg', { viewBox: '0 0 ' + W + ' ' + H, width: W, height: H, 'class': 'pw-svg' }, stage);
      var settle = !reduce();
      gs.forEach(function (g, gi) {
        var R = g.R * g.s, b = g.ix === -1 ? null : d.beats[g.ix];
        var el = mk('g', { 'class': 'pw-cluster', tabindex: 0, role: 'button', 'data-ix': g.ix,
          'aria-label': b ? g.label + ' ' + g.count + '. ' + plural(b.creators, 'creator', 'creators') + ' who cover it published ' + plural(b.pieces, 'piece', 'pieces') + ' this week. Open details.' : g.label + '. Creators grouped here: ' + fmtN(d.more.creators) + '. Open the list of beats.' }, svg);
        el.style.setProperty('--tx', g.cx + 'px'); el.style.setProperty('--ty', g.cy + 'px'); el.style.setProperty('--sx', W / 2 + 'px'); el.style.setProperty('--sy', H / 2 + 'px');
        if (settle) { el.classList.add('pw-pre'); el.style.transitionDelay = Math.min(gi * 22, 260) + 'ms'; }
        mk('circle', { 'class': 'pw-hull', r: R }, el);
        g.kids.forEach(function (k) { var c = mk('circle', { 'class': 'pw-dot', cx: k.x * g.s, cy: k.y * g.s, r: Math.max(1.1, Math.sqrt(k.p) * g.s) }, el); c.__who = k; });
        var rows = g.lines.length + (g.count ? 1 : 0);
        g.lines.forEach(function (ln, li) { var t = mk('text', { 'class': 'pw-label', 'text-anchor': 'middle', 'aria-hidden': 'true', y: (li - (rows - 1) / 2) * 14 + 4 }, el); t.textContent = ln; });
        if (g.count) { var t2 = mk('text', { 'class': 'pw-label pw-count', 'text-anchor': 'middle', 'aria-hidden': 'true', y: (g.lines.length - (rows - 1) / 2) * 14 + 4 }, el); t2.textContent = g.count; }
      });
      if (settle) requestAnimationFrame(function () { requestAnimationFrame(function () { Array.prototype.forEach.call(svg.querySelectorAll('.pw-pre'), function (e) { e.classList.remove('pw-pre'); }); }); });
      sync();
    }
    function sync() {
      Array.prototype.forEach.call(stage.querySelectorAll('.pw-cluster'), function (el) {
        var ix = Number(el.getAttribute('data-ix'));
        el.classList.toggle('is-on', ix === pinned || ix === hover);
        el.classList.toggle('is-pinned', ix === pinned);
        el.setAttribute('aria-pressed', ix === pinned ? 'true' : 'false');
      });
    }

    function tabItems(b, k) {
      return '<ol class="pw-list">' + (b.tabs[k] || []).map(function (r) {
        return '<li><span class="pw-name">' + (r.url ? ext(r.url, r.name) : esc(r.name)) + '</span><span class="pw-why">' + esc(r.why) + '</span>' +
          (r.piece ? '<span class="pw-why">' + ext(r.piece_url, r.piece) + '</span>' : '') + '</li>';
      }).join('') + '</ol>';
    }
    function renderPanel(ix) {
      var h, b = ix === -1 ? null : d.beats[ix];
      var close = '<button type="button" class="btn btn--secondary pw-close" aria-label="Close details">Close</button>';
      if (b) {
        var tabs = TABS.filter(function (t) { return (b.tabs[t[0]] || []).length; });
        if (tabs.length && !tabs.some(function (t) { return t[0] === tab; })) tab = tabs[0][0];
        var so = b.one_piece;
        h = '<div class="pw-phead"><h3 id="pw-title" tabindex="-1">' + esc(b.name) + '</h3>' + close + '</div>' +
          '<p class="pw-count">' + fmtN(b.creators) + ' creators who cover ' + esc(b.name) + ' published ' + fmtN(b.pieces) + ' pieces this week.</p>' +
          (so ? '<h4 class="pw-sub">One piece to read</h4><p class="pw-one">' + ext(so.url, so.title) + '<span class="pw-by">' + esc(so.author) + ' · ' + esc(fmtD(so.date)) + '</span><span class="pw-why">' + esc(so.reason) + '</span></p>' : '') +
          (!so && b.fallback_piece ? '<h4 class="pw-sub">' + esc(b.fallback_piece.label) + '</h4><p class="pw-one">' + ext(b.fallback_piece.url, b.fallback_piece.title) + '<span class="pw-by">' + esc(b.fallback_piece.author) + ' · ' + esc(fmtD(b.fallback_piece.date)) + '</span></p>' : '') +
          (tabs.length ? '<div class="pw-tabs" role="group" aria-label="Lists">' + tabs.map(function (t) { return '<button type="button" class="btn btn--secondary pw-tab' + (t[0] === tab ? ' is-selected' : '') + '" data-tab="' + t[0] + '" aria-pressed="' + (t[0] === tab) + '">' + t[1] + '</button>'; }).join('') + '</div><div class="pw-body">' + tabItems(b, tab) + '</div>'
            : '<h4 class="pw-sub">Most pieces this week</h4><ol class="pw-list">' + b.top_creators.map(function (r) { return '<li><span class="pw-name">' + (r[2] ? ext(r[2], r[0]) : esc(r[0])) + '</span><span class="pw-n">' + plural(r[1], 'piece', 'pieces') + '</span></li>'; }).join('') + '</ol>') +
          '<div class="pw-actions"><a class="link-instruction" href="' + beatHref(b) + '">See ' + esc(b.name) + ' in Pulse →</a></div>';
      } else {
        h = '<div class="pw-phead"><h3 id="pw-title" tabindex="-1">' + fmtN(d.more.beat_count) + ' more beats</h3>' + close + '</div>' +
          '<p class="pw-count">' + fmtN(d.more.creators) + ' creators sit here because the largest beat they cover is not one of the ten shown.</p>' +
          '<ul class="pw-more">' + d.more.beats.map(function (r) { return '<li><span>' + esc(r[0]) + '</span><span class="pw-n">' + plural(r[1], 'creator', 'creators') + ', ' + plural(r[2], 'piece', 'pieces') + '</span></li>'; }).join('') + '</ul>';
      }
      panel.innerHTML = h; panel.classList.add('has-content');
    }
    panel.addEventListener('click', function (e) {
      if (e.target.closest('.pw-close')) { closePanel(); return; }
      var t = e.target.closest('.pw-tab');
      if (t) { tab = t.getAttribute('data-tab'); Array.prototype.forEach.call(panel.querySelectorAll('.pw-tab'), function (x) { x.classList.toggle('is-selected', x === t); x.setAttribute('aria-pressed', x === t); }); panel.querySelector('.pw-body').innerHTML = tabItems(d.beats[cur], tab); }
    });
    function openPanel(ix, focus) {
      cur = ix; renderPanel(ix); panel.classList.add('open');
      if (focus) { var t = panel.querySelector('#pw-title'); if (t) t.focus({ preventScroll: true }); }
    }
    function closePanel() {
      pinned = -2; hover = -2; sync(); panel.classList.remove('open', 'has-content'); panel.innerHTML = hint;
    }

    var hoverOK = window.matchMedia('(hover: hover) and (pointer: fine)'), dwell = null;
    function showTip(txt, e) { var r = wrap.getBoundingClientRect(); tip.textContent = txt; tip.hidden = false; tip.style.left = Math.min(e.clientX - r.left + 14, r.width - 180) + 'px'; tip.style.top = (e.clientY - r.top + 16) + 'px'; }
    stage.addEventListener('pointerover', function (e) {
      if (!hoverOK.matches) return;
      var cl = e.target.closest('.pw-cluster'); if (!cl) return;
      var ix = Number(cl.getAttribute('data-ix')); hover = ix; sync(); clearTimeout(dwell);
      if (pinned === -2) dwell = setTimeout(function () { if (hover === ix) openPanel(ix, false); }, 120);
    });
    stage.addEventListener('pointermove', function (e) {
      if (!hoverOK.matches) return;
      var dot = e.target.closest('.pw-dot');
      if (dot && dot.__who) showTip(dot.__who.n + ' · ' + plural(dot.__who.p, 'piece', 'pieces'), e);
      else { var cl = e.target.closest('.pw-cluster'); if (cl) { var ix = Number(cl.getAttribute('data-ix')); showTip(ix === -1 ? fmtN(d.more.beat_count) + ' more beats' : d.beats[ix].name + ' · ' + fmtN(d.beats[ix].creators) + ' creators', e); } else tip.hidden = true; }
    });
    stage.addEventListener('pointerleave', function () { hover = -2; clearTimeout(dwell); tip.hidden = true; sync(); });
    stage.addEventListener('click', function (e) {
      var cl = e.target.closest('.pw-cluster'); if (!cl) return;
      var ix = Number(cl.getAttribute('data-ix'));
      pinned = pinned === ix && !hoverOK.matches ? -2 : ix;
      if (pinned === -2) { closePanel(); return; }
      sync(); openPanel(ix, !hoverOK.matches);
    });
    stage.addEventListener('keydown', function (e) {
      var cl = e.target.closest && e.target.closest('.pw-cluster'); if (!cl) return;
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); var ix = Number(cl.getAttribute('data-ix')); pinned = ix; sync(); openPanel(ix, true); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && panel.classList.contains('open') && pinned !== -2) { var el = stage.querySelector('.pw-cluster.is-pinned'); closePanel(); if (el) el.focus(); }
    });
    var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(render, 160); });

    /* If d3 can't load: the same beats as a tappable list, same panel. */
    function listFallback() {
      stage.innerHTML = '<ul class="pw-beatlist">' + d.beats.map(function (b, i) { return '<li><button type="button" class="btn btn--secondary" data-ix="' + i + '">' + esc(b.name) + '<span class="pw-n">' + plural(b.creators, 'creator', 'creators') + '</span></button></li>'; }).join('') + '</ul>';
      stage.addEventListener('click', function (e) { var b = e.target.closest('button[data-ix]'); if (b) { pinned = Number(b.getAttribute('data-ix')); openPanel(pinned, true); } });
    }
    d3Ready().then(function () {
      render();
      /* Wide screens open on the first beat that has the full lens (one piece to read + tabs), so the panel is never empty. On a phone the panel is a sheet, so it stays closed until a tap. */
      var first = -1; d.beats.forEach(function (b, i) { if (first < 0 && b.one_piece) first = i; });
      if (first >= 0 && window.matchMedia('(min-width: 900px)').matches) openPanel(first, false);
    }, listFallback);
  }

  /* ── cluster lines ── */
  function clusterLines(d) {
    Array.prototype.forEach.call(document.querySelectorAll('[data-pulse-beat]'), function (card) {
      var f = find(d, card.getAttribute('data-pulse-beat')); if (!f || !f.beat) return;
      var p = document.createElement('p'); p.className = 'pw-cluster-line';
      p.textContent = 'This week: ' + fmtN(f.beat.creators) + ' active';
      var tgt = card.querySelector('.cluster-creators') || card; tgt.parentNode.insertBefore(p, tgt);
    });
  }

  /* No reviewed data: the hero's right half goes away and the left column takes the full width (no empty half). */
  function soloHero(host) {
    var col = host.closest('.hero-right'), box = host.closest('.hero-container');
    if (col) col.hidden = true;
    if (box) box.classList.add('hero-container--solo');
  }

  function mount(host, size, beatName) {
    css();
    return load().then(function (d) {
      if (!d) { if (size === 'hero') soloHero(host); return false; }
      if (size === 'hero') hero(host, d);
      else if (size === 'strip') strip(host, d);
      else if (size === 'beat') { if (!beatBox(host, d, beatName)) return false; }
      else return false;
      host.hidden = false; host.setAttribute('data-pw-done', '1');
      return true;
    });
  }
  window.AtlasPulse = { mount: mount, load: load, find: find };

  function init() {
    var nodes = document.querySelectorAll('[data-pulse-widget]');
    Array.prototype.forEach.call(nodes, function (n) { if (!n.getAttribute('data-pw-done')) mount(n, n.getAttribute('data-pulse-widget'), n.getAttribute('data-beat')); });
    if (document.querySelector('[data-pulse-beat]')) load().then(function (d) { if (d) { css(); clusterLines(d); } });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
