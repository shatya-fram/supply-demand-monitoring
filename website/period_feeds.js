/* Period bootstrap (owner request 4 Nov 2026, extended 2 Dec 2026; docs/assessments/period_landing_page.md, period_toggle.md).
   The whole report follows ONE period pair, chosen on the landing page (#/home) or with `per=` in the shareable link (#/<view>?per=...&...):
     (none)  live      MTD running month vs LMTD month before   = the live feeds in data/
     oct               Full Month October  vs Full Month September = frozen October close in archive/2026-10/
     fmnov             Full Month November vs Full Month October   = frozen November close in archive/2026-11/
   Switching reloads the page: the swapped feeds are written as <script> tags before app.js runs, so no cache, index or memo of
   app.js / stock.js / outlet_profile.js can hold data of another period.
   Not swapped: territory master, map, catalogues, DSE flags, Vanguard (current only) and Review Periode (period_history.js, month-agnostic).
   In the offline bundle (scripts/build_offline_html.py) the same feeds are inline; the archives listed in window.IJ_BUNDLE_PERIODS are embedded. */
(function () {
  var FEEDS = ['dse_visits_feed', 'sellin_feed', 'penjualan_feed', 'demand_feed', 'dse_kpi_feed', 'endbal_feed', 'target_feed', 'dse_coverage',
    'ga_feed', 'ga_site_feed', 'kro_feed', 'stock_feed'];
  /* every frozen close: id used in the link, month folder, month words of the pair, extra month-specific feeds that exist only from November 2026 */
  var ARCHIVES = {
    oct:   { id: 'oct',   month: '2026-10', cur: 'Okt', prev: 'Sep', dir: 'archive/2026-10/', title: 'FM Okt vs FM Sep', extras: [] },
    fmnov: { id: 'fmnov', month: '2026-11', cur: 'Nov', prev: 'Okt', dir: 'archive/2026-11/', title: 'FM Nov vs FM Okt', extras: ['kpi_nov_feed', 'program_daily_feed', 'program_target_feed'] }
  };
  var hash = (typeof window !== 'undefined' && window.location && window.location.hash) || '';
  var m = /[?&]per=(oct|fmnov)(?:&|$)/.exec(hash);
  var per = m ? m[1] : 'nov';   /* 'nov' = the live pair (kept for old code / links); the archives are 'oct' and 'fmnov' */
  var A = ARCHIVES[per] || null;
  var bundled = !!window.IJ_BUNDLED;
  if (bundled && A && (window.IJ_BUNDLE_PERIODS || ['oct']).indexOf(per) < 0) { per = 'nov'; A = null; }   /* archive not inside this bundle: fall back to the live feeds */
  window.IJ_PER = per;
  window.IJ_ARCHIVES = ARCHIVES;
  window.IJ_PERIOD = { per: per, archive: A || ARCHIVES.oct, archives: ARCHIVES, feeds: FEEDS, slim: (A ? A.dir : 'data/') + 'kro_slim.js', bundled: bundled ? (window.IJ_BUNDLE_PERIODS || ['oct']) : null };
  window.IJ_SET_PERIOD = function (p, view) {   /* keeps view, tabs and filters of the current link; only `per` changes. With `view` it opens that view with no filters (landing page). */
    var h = view ? '#/' + view : (window.location.hash || '#/mb_overall').replace(/([?&])per=[^&]*&?/, '$1').replace(/[?&]$/, '');
    if (p === 'oct' || p === 'fmnov') h += (h.indexOf('?') >= 0 ? '&' : '?') + 'per=' + p;
    if (window.IJ_SPLIT && window.parent && window.parent !== window) {   /* portal build: archives live in extra encrypted files the portal page fetches; it reloads this frame with them */
      window.parent.postMessage({ type: 'ijp-period', per: (p === 'oct' || p === 'fmnov') ? p : 'nov', hash: h }, '*'); return;
    }
    try { window.history.replaceState(null, '', h); } catch (e) { window.location.hash = h; }
    window.location.reload();
  };
  if (bundled) return;   /* offline bundle: the feeds follow as inline scripts */
  var dir = A ? A.dir : 'data/', out = '';
  /* coverage of every frozen close (cut days, GA day) for the landing page; tiny files written by stage_period_archive.py */
  Object.keys(ARCHIVES).forEach(function (k) { out += '<script src="' + ARCHIVES[k].dir + 'meta.js"><\/script>'; });
  FEEDS.forEach(function (f) { out += '<script src="' + dir + f + '.js"><\/script>'; });
  document.write(out);
})();
