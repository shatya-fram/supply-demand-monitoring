/* Month-specific feeds frozen with a closed month (KPI & Insentif, Program Harian / Target; docs/assessments/period_landing_page.md).
   index.html loads the live copies; when the link says per=fmnov the archived copies are written here and replace the same globals
   (kpi_nov.js, app.js read them lazily). The October archive has none of them: those views keep their "current period only" notes. */
(function () {
  var P = window.IJ_PERIOD, A = P && P.archive;
  if (window.IJ_BUNDLED || !P || P.per === 'nov' || !A || !A.extras || !A.extras.length) return;
  var out = '';
  A.extras.forEach(function (f) { out += '<script src="' + A.dir + f + '.js"><\/script>'; });
  document.write(out);
})();
