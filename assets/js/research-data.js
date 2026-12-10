/* Shared reader for data/research.json (Atlas Labs). Vanilla JS, no build step.
   One place decides what is public: it drops anything not live (status "scheduled", "coming", "placeholder"),
   follows the Nodes and Networks time gate (assets/js/nn-gate.js sets window.ATLAS_NN_LIVE), and sorts newest first.
   Surfaces that use it: /research hub, homepage "Now publishing" band and research module, /for-brands, lab-footer.js.
   API: AtlasResearch.load() -> Promise<{research, pieces}>   (cached; pieces = live, newest first)
        AtlasResearch.featured(pieces, n) / .latest(pieces, n) / .keyNumbers(pieces) -> Promise<[{piece, value, label}]>
        AtlasResearch.safeUrl / .fmtDate / .thread(pieces, slug) helpers.
   Any failure resolves to an empty list so a surface keeps its static markup and nothing is invented. */
(function () {
  'use strict';
  var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var cache = null;

  function safeUrl(u) {
    if (!u) return '';
    if (u.charAt(0) === '/' && u.charAt(1) !== '/') return u;
    return /^https:\/\//i.test(u) ? u : '';
  }
  function fmtDate(d) {
    var m = /^(\d{4})-(\d{2})(?:-(\d{2}))?/.exec(d || '');
    if (!m) return '';
    var mon = MONTHS[+m[2] - 1];
    return m[3] ? mon + ' ' + (+m[3]) + ', ' + m[1] : mon + ' ' + m[1];
  }
  function byDateDesc(a, b) { return (b.date || '').localeCompare(a.date || ''); }
  function isPublic(p) {
    if (!p || !p.slug || !p.title || p.status !== 'live') return false;
    if (p.gate === 'nn' && window.ATLAS_NN_LIVE === false) return false;
    return true;
  }
  function load() {
    if (cache) return cache;
    cache = fetch('/data/research.json', { credentials: 'omit' })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (research) {
        // N&N carries "gate": "nn" and an older status; the gate decides, as in research-hub.js
        var pieces = (research.pieces || []).map(function (p) {
          return p && p.gate === 'nn' && p.status !== 'scheduled' ? Object.assign({}, p, { status: 'live' }) : p;
        }).filter(isPublic).sort(byDateDesc);
        return { research: research, pieces: pieces };
      })
      .catch(function () { return { research: {}, pieces: [] }; });
    return cache;
  }
  function featured(pieces, n) { return pieces.filter(function (p) { return p.featured; }).slice(0, n || 3); }
  function latest(pieces, n) { return pieces.slice(0, n || 4); }
  function thread(pieces, slug) {
    var me = pieces.filter(function (p) { return p.slug === slug; })[0];
    return me && me.thread ? pieces.filter(function (p) { return p.thread === me.thread && p.slug !== slug; }) : [];
  }
  /* key_number {value_key, stats_file, label} -> the live value, or nothing when the key does not resolve */
  function keyNumbers(pieces) {
    var withKey = pieces.filter(function (p) { return p.key_number && p.key_number.value_key && safeUrl(p.key_number.stats_file); });
    var files = {};
    return Promise.all(withKey.map(function (p) {
      var f = p.key_number.stats_file;
      files[f] = files[f] || fetch(f, { credentials: 'omit' }).then(function (r) { return r.json(); }).catch(function () { return {}; });
      return files[f].then(function (j) {
        var v = j[p.key_number.value_key];
        return v == null || v === '' ? null : { piece: p, value: typeof v === 'number' ? v.toLocaleString('en-US') : String(v), label: p.key_number.label || '' };
      });
    })).then(function (rows) { return rows.filter(function (r) { return r && r.label; }); });
  }
  window.AtlasResearch = { load: load, featured: featured, latest: latest, thread: thread, keyNumbers: keyNumbers, safeUrl: safeUrl, fmtDate: fmtDate };
})();
