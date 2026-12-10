/* The bridge: one line and one link on every free surface, always the same.
   Markup: <div data-bridge></div>   (renders a light section)   or   AtlasBridge.mount(node, true)   (inline, inside another section)
   It loads research-hub.css itself if the page doesn't, so pages like pulse.html need only this script. */
(function () {
  'use strict';
  var LINE = 'Need this for your issue, market or beat?';
  var LINK = { text: 'Work with us →', href: '/work-with-us' };

  function css() {
    if (document.querySelector('link[href$="research-hub.css"]')) return;
    var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/assets/css/research-hub.css';
    document.head.appendChild(l);
  }
  function mount(host, inline) {
    if (!host || host.getAttribute('data-bridge-done')) return;
    css();
    var p = document.createElement('p'); p.className = 'bridge-line'; p.textContent = LINE;
    var a = document.createElement('a'); a.className = 'link-instruction'; a.href = LINK.href; a.textContent = LINK.text;
    var box = document.createElement('div'); box.className = 'bridge-box'; box.appendChild(p); box.appendChild(a);
    host.textContent = '';
    if (inline) { host.className = 'bridge bridge--inline'; host.appendChild(box); }
    else {
      host.className = 'rh-sec bridge';
      var inn = document.createElement('div'); inn.className = 'rh-in'; inn.appendChild(box); host.appendChild(inn);
    }
    host.setAttribute('data-bridge-done', '1');
  }
  window.AtlasBridge = { mount: mount };
  function init() { Array.prototype.forEach.call(document.querySelectorAll('[data-bridge]'), function (n) { mount(n, false); }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
