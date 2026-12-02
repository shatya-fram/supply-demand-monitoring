/* Where an audit / render check reads a feed from. PER=oct reads the frozen October close (website/archive/2026-10), PER=fmnov the frozen
   November close (website/archive/2026-11): the feeds the period selector swaps in. It sets window.IJ_PER like period_feeds.js does;
   default is the live feeds in website/data. Contract: docs/assessments/period_toggle.md, period_landing_page.md */
const path = require('path');
const SWAP = new Set(['dse_visits_feed.js', 'sellin_feed.js', 'penjualan_feed.js', 'demand_feed.js', 'dse_kpi_feed.js', 'endbal_feed.js', 'target_feed.js', 'dse_coverage.js', 'ga_feed.js', 'ga_site_feed.js', 'kro_feed.js', 'kro_slim.js', 'stock_feed.js']);
const ARCH = { oct: { month: '2026-10', cur: 'Okt', prev: 'Sep', extras: [] }, fmnov: { month: '2026-11', cur: 'Nov', prev: 'Okt', extras: ['kpi_nov_feed.js', 'program_daily_feed.js', 'program_target_feed.js'] } };
const PER = ARCH[process.env.PER] ? process.env.PER : null;
const OCT = PER === 'oct';   /* kept: October close rules (old Effective Call basis) */
if (PER) { global.IJ_PER = PER; global.IJ_PERIOD = { per: PER, archive: ARCH[PER] }; }
module.exports = function feedPath(root, f) { return path.join(root, 'website', PER && (SWAP.has(f) || ARCH[PER].extras.indexOf(f) >= 0) ? 'archive/' + ARCH[PER].month : 'data', f); };
module.exports.oct = OCT;
module.exports.per = PER;
