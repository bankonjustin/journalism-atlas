/* Homepage Pulse module, live part. Reads /data/pulse-latest.json, which exists only after Justin approves an issue
   (pipelines/pulse/pulse_v2_apply.py writes it from the reviewed week, never from an unreviewed one).
   No file, no reviewed_by, or any missing field: the module keeps its static markup and nothing is invented. */
(function () {
  'use strict';
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function ok(u) { return /^https:\/\//i.test(u || ''); }
  function init() {
    var host = document.querySelector('[data-pulse-latest]');
    if (!host) return;
    fetch('/data/pulse-latest.json', { credentials: 'omit' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
      if (!d || !d.reviewed_by || !d.issue || !d.creators || !d.pieces || !d.top_cluster || !d.top_cluster.label) return;
      host.appendChild(el('p', 'pulse-sub measure', 'No. ' + d.issue + (d.week_label ? ' · ' + d.week_label : '')));
      host.appendChild(el('p', 'pulse-headline', d.creators + ' creators in the Atlas published ' + d.pieces + ' pieces this week.'));
      host.appendChild(el('p', 'pulse-sub measure', 'Biggest story: ' + d.top_cluster.label + '. ' + d.top_cluster.creators + ' independents covered it.'));
      var names = (d.breaking_out || []).filter(function (b) { return b && b.name && ok(b.url); }).slice(0, 3);
      if (names.length) {
        var p = el('p', 'pulse-sub measure', 'Breaking out: ');
        names.forEach(function (b, i) {
          if (i) p.appendChild(document.createTextNode(', '));
          var a = el('a', 'link-instruction', b.name); a.href = b.url; a.target = '_blank'; a.rel = 'noopener noreferrer'; p.appendChild(a);
        });
        host.appendChild(p);
      }
      host.hidden = false;
    }).catch(function () {});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
