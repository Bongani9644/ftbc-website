/* FTBC tenders widget
   Shows the daily eTenders data (tenders.json) on the website.

   Full tenders page:   <div data-ftbc-tenders="full"></div>
   Homepage panel:      <div data-ftbc-tenders="lead" data-count="6"></div>
   Then, once per page: <script src="/ftbc-tenders.js" defer></script>
   Optional: data-src="/tenders.json" if the file lives somewhere else. */
(function () {
  var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var CATS = ['All', 'Construction', 'Professional services', 'Supplies', 'Fleet & machinery', 'Waste & cleaning', 'ICT', 'Training', 'Other'];
  var CSS = '' +
    '.ftt{font-family:Inter,system-ui,sans-serif;color:#14333F}' +
    '.ftt a{color:#0B6888;font-weight:600}' +
    '.ftt-bar{display:flex;flex-wrap:wrap;gap:16px 28px;align-items:flex-end;padding:16px 0;border-top:1px solid #CFC5B3;border-bottom:1px solid #CFC5B3}' +
    '.ftt-lbl{font-size:13px;font-weight:700;margin-bottom:8px}' +
    '.ftt-seg{display:flex;border:2px solid #14333F;border-radius:999px;overflow:hidden}' +
    '.ftt-seg button{min-height:44px;padding:0 16px;border:0;background:#fff;color:#14333F;font:600 14px Inter,sans-serif;cursor:pointer}' +
    '.ftt-cats{display:flex;flex-wrap:wrap;gap:6px}' +
    '.ftt-cats button{min-height:40px;padding:0 14px;border:1px solid #CFC5B3;border-radius:999px;background:#fff;color:#14333F;font:500 14px Inter,sans-serif;cursor:pointer}' +
    '.ftt button[aria-pressed=true]{background:#0B6888;color:#fff;border-color:#0B6888}' +
    '.ftt-meta{margin-left:auto;font-size:14px;color:#33454C}' +
    '.ftt-wrap{overflow-x:auto}' +
    '.ftt table{width:100%;min-width:760px;border-collapse:collapse;font-size:15px}' +
    '.ftt th{text-align:left;padding:12px;border-bottom:2px solid #14333F}' +
    '.ftt td{padding:14px 12px;border-bottom:1px solid #DDD3C3;vertical-align:top;line-height:1.4}' +
    '.ftt tbody tr:hover{background:#FBF8F2}' +
    '.ftt-sub{display:block;font-size:13px;color:#4A5A61;margin-top:4px;font-weight:400}' +
    '.ftt-left{display:block;font-size:13px;font-weight:600}' +
    '.ftt-soon{color:#B04A00}.ftt-ok{color:#2F6A3A}' +
    '.ftt-lead a.ftt-row{display:grid;grid-template-columns:56px minmax(0,1fr);gap:14px;align-items:center;padding:12px 22px;border-top:1px solid #EEE8DD;text-decoration:none;color:#14333F;font-weight:400}' +
    '.ftt-lead a.ftt-row:hover{background:#F4EFE6}' +
    '.ftt-date{border-radius:12px;text-align:center;padding:7px 0;line-height:1.05}' +
    '.ftt-day{display:block;font-family:Manrope,sans-serif;font-weight:800;font-size:20px}' +
    '.ftt-mon{display:block;font-size:11px;font-weight:700}' +
    '.ftt-empty{padding:24px 0;color:#33454C}' +
    '.ftt-search{flex:1 1 260px}.ftt-search input{width:100%;min-height:48px;border:2px solid #14333F;border-radius:999px;padding:0 18px;font:400 16px Inter,sans-serif;color:#14333F;background:#fff}' +
    '.ftt-soonpill{display:inline-block;background:#FDE3BE;color:#8A4B00;font-weight:700;padding:2px 10px;border-radius:999px}' +
    '.ftt tr.ftt-hot td:first-child{box-shadow:inset 4px 0 0 #F69819}' +
    '.ftt-wa{display:inline-flex;align-items:center;gap:6px;margin-top:8px;font-size:13px;font-weight:700;color:#1B7F4B!important;text-decoration:none}' +
    '@media(max-width:640px){.ftt table{min-width:0}.ftt .stack thead{display:none}.ftt .stack tr{display:grid;padding:12px 0 12px 12px;border-bottom:1px solid #DDD3C3}.ftt .stack td{border:0;padding:3px 0}.ftt tr.ftt-hot{box-shadow:inset 4px 0 0 #F69819}.ftt tr.ftt-hot td:first-child{box-shadow:none}.ftt-meta{margin-left:0}}';

  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (html != null) e.innerHTML = html;
    return e;
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function safeUrl(u) { return /^https:\/\//i.test(u || '') ? u : 'https://www.etenders.gov.za'; }
  var KEEP = /^(CIDB|SMME|SMMES|ICT|PPE|OHS|CCTV|LED|SOE|SOES|EPWP|ESD|SLP|FTM|SDM|LM|DM|RAL|LEDET|SAPS|IT|HVAC|COVID|TB|HIV|UPS|GPS|ERF|N1|R37|R555|M3|KWH|MV|LV|EXT)$/;
  function nice(t) {
    t = String(t || '');
    if (/[a-z]/.test(t)) return t;
    var out = t.toLowerCase().replace(/[a-z0-9]+/gi, function (w) { var u = w.toUpperCase(); return KEEP.test(u) || /\d/.test(w) && /[a-z]/i.test(w) && w.length <= 5 ? (u === 'KWH' ? 'kWh' : u) : w; });
    out = out.replace(/(\d)\s?kwh\b/gi, '$1 kWh').replace(/(\d)\s?mva\b/gi, '$1 MVA');
    return out.charAt(0).toUpperCase() + out.slice(1);
  }
  function daysLeft(iso) { return Math.ceil((new Date(iso) - new Date()) / 86400000); }
  function dateText(iso) { var d = new Date(iso); return d.getDate() + ' ' + MONTHS[d.getMonth()] + ' ' + d.getFullYear(); }
  function updated(iso) { var d = new Date(iso); return d.getDate() + ' ' + MONTHS[d.getMonth()] + ' ' + d.getFullYear(); }

  function renderFull(root, data) {
    var state = { area: 'local', cat: 'All', q: '' };
    var open = data.tenders.filter(function (t) { return daysLeft(t.closes) >= 0; });
    root.innerHTML = '';
    var bar = el('div', { class: 'ftt-bar' });
    var areaBox = el('div', null, '<div class="ftt-lbl">Area</div>');
    var seg = el('div', { class: 'ftt-seg', role: 'group', 'aria-label': 'Area' });
    [['local', 'Fetakgomo Tubatse & Sekhukhune'], ['limpopo', 'All Limpopo']].forEach(function (a) {
      var b = el('button', { type: 'button', 'data-area': a[0] }, esc(a[1]));
      b.onclick = function () { state.area = a[0]; draw(); };
      seg.appendChild(b);
    });
    areaBox.appendChild(seg);
    var catBox = el('div', null, '<div class="ftt-lbl">Type of work</div>');
    var cats = el('div', { class: 'ftt-cats' });
    CATS.forEach(function (c) {
      var b = el('button', { type: 'button', 'data-cat': c }, esc(c));
      b.onclick = function () { state.cat = c; draw(); };
      cats.appendChild(b);
    });
    catBox.appendChild(cats);
    var meta = el('div', { class: 'ftt-meta' });
    var searchBox = el('div', { class: 'ftt-search' }, '<label class="ftt-lbl" for="ftt-q">Search</label>');
    var q = el('input', { id: 'ftt-q', type: 'search', placeholder: 'Keyword, buyer or tender number', autocomplete: 'off' });
    q.oninput = function () { state.q = q.value.trim().toLowerCase(); draw(); };
    searchBox.appendChild(q);
    bar.appendChild(searchBox); bar.appendChild(areaBox); bar.appendChild(catBox); bar.appendChild(meta);
    var wrap = el('div', { class: 'ftt-wrap' });
    root.appendChild(bar); root.appendChild(wrap);

    function draw() {
      seg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-area') === state.area); });
      cats.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-cat') === state.cat); });
      var rows = open.filter(function (t) {
        var hay = (t.title + ' ' + t.ref + ' ' + t.buyer + ' ' + t.category).toLowerCase();
        return (state.q ? true : (state.area === 'limpopo' || t.area === 'local')) && (state.cat === 'All' || t.category === state.cat) && (!state.q || hay.indexOf(state.q) > -1);
      });
      var soon = rows.filter(function (t) { return daysLeft(t.closes) <= 7; }).length;
      meta.innerHTML = '<strong>' + rows.length + '</strong> open' + (soon ? ' · <span class="ftt-soonpill">' + soon + ' closing this week</span>' : '') + '<br>Updated ' + esc(updated(data.fetchedAt)) + (state.q ? ' · searching all Limpopo' : '');
      if (!rows.length) { wrap.innerHTML = '<p class="ftt-empty">No open tenders match these filters today. Try All Limpopo or a different type of work.</p>'; return; }
      var html = '<table class="stack"><thead><tr><th style="width:120px">Closes</th><th>Tender</th><th style="width:210px">Buyer</th><th style="width:190px">Tender documents</th></tr></thead><tbody>';
      rows.forEach(function (t) {
        var n = daysLeft(t.closes);
        var dl = (t.documents || []).filter(function (d) { return /^https:\/\//i.test(d.url || ''); });
        var link = dl.length
          ? '<a href="' + esc(dl[0].url) + '" target="_blank" rel="noopener">View tender ↗</a><span class="ftt-sub">' + esc(nice(dl[0].title || 'Tender document')) + '</span>' +
            dl.slice(1).map(function (d) { return '<a href="' + esc(d.url) + '" target="_blank" rel="noopener" class="ftt-sub">' + esc(nice(d.title || 'Document')) + ' ↗</a>'; }).join('')
          : '<a href="https://www.etenders.gov.za/Home/opportunities?id=1" target="_blank" rel="noopener">Find on eTenders ↗</a><span class="ftt-sub">Search for ' + esc(t.ref) + '</span>';
        var share = 'https://wa.me/?text=' + encodeURIComponent(nice(t.title) + ' (' + t.ref + '), ' + t.buyer + '. Closes ' + dateText(t.closes) + '. ' + (dl.length ? dl[0].url : location.href));
        link += '<a class="ftt-wa" href="' + esc(share) + '" target="_blank" rel="noopener" aria-label="Share ' + esc(t.ref) + ' on WhatsApp"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.2-.3-.2-.5-.3z"/></svg>Share</a>';
        html += '<tr' + (n <= 7 ? ' class="ftt-hot"' : '') + '><td><strong>' + esc(dateText(t.closes)) + '</strong><span class="ftt-left ' + (n <= 14 ? 'ftt-soon' : 'ftt-ok') + '">' + (n === 0 ? 'Closes today' : n === 1 ? '1 day left' : n + ' days left') + '</span></td>' +
          '<td><strong style="font-weight:600">' + esc(nice(t.title)) + '</strong><span class="ftt-sub">' + esc(t.ref) + ' · ' + esc(t.category) + '</span></td>' +
          '<td>' + esc(t.buyer) + '</td>' +
          '<td>' + link + '</td></tr>';
      });
      wrap.innerHTML = html + '</tbody></table>';
    }
    draw();
  }

  function renderLead(root, data) {
    var n = parseInt(root.getAttribute('data-count') || '6', 10);
    var link = root.getAttribute('data-link') || '/tenders';
    var rows = data.tenders.filter(function (t) { return t.area === 'local' && daysLeft(t.closes) >= 0; }).slice(0, n);
    root.classList.add('ftt-lead');
    if (!rows.length) { root.innerHTML = '<p class="ftt-empty" style="padding:16px 22px">No local tenders open today. <a href="' + esc(link) + '">See all Limpopo tenders</a></p>'; return; }
    var TINTS = [['#FDE3BE', '#8A4B00'], ['#DCEEF4', '#0B6888'], ['#E2F0E4', '#2F6A3A'], ['#E7ECEE', '#14333F']];
    root.innerHTML = rows.map(function (t, i) {
      var d = new Date(t.closes), c = TINTS[i % 4];
      return '<a class="ftt-row" href="' + esc(link) + '"><span class="ftt-date" style="background:' + c[0] + ';color:' + c[1] + '"><span class="ftt-day">' + d.getDate() + '</span><span class="ftt-mon">' + MONTHS[d.getMonth()].toUpperCase() + '</span></span>' +
        '<span style="min-width:0"><span style="display:block;font-weight:600;font-size:15px;line-height:1.35;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden">' + esc(nice(t.title)) + '</span><span class="ftt-sub" style="margin-top:2px">' + esc(t.buyer) + '</span></span></a>';
    }).join('');
  }
  function setCounts(data) {
    var open = data.tenders.filter(function (t) { return daysLeft(t.closes) >= 0; });
    document.querySelectorAll('[data-ftbc-tender-count]').forEach(function (e) { e.textContent = open.length; });
    document.querySelectorAll('[data-ftbc-local-count]').forEach(function (e) { e.textContent = open.filter(function (t) { return t.area === 'local'; }).length; });
  }

  function init() {
    var nodes = document.querySelectorAll('[data-ftbc-tenders]');
    if (!nodes.length) {
      if (document.querySelector('[data-ftbc-tender-count],[data-ftbc-local-count]')) {
        fetch('tenders.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(setCounts).catch(function () {});
      }
      return;
    }
    if (!document.getElementById('ftt-css')) { var s = el('style', { id: 'ftt-css' }); s.textContent = CSS; document.head.appendChild(s); }
    var cache = {};
    nodes.forEach(function (root) {
      root.classList.add('ftt');
      var src = root.getAttribute('data-src') || '/tenders.json';
      cache[src] = cache[src] || fetch(src, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
      cache[src].then(function (data) {
        setCounts(data);
        if (root.getAttribute('data-ftbc-tenders') === 'lead') renderLead(root, data); else renderFull(root, data);
      }).catch(function () {
        root.innerHTML = '<p class="ftt-empty">Tenders could not be loaded right now. See them on <a href="https://www.etenders.gov.za" target="_blank" rel="noopener">eTenders</a>.</p>';
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
