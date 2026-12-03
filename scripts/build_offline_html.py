#!/usr/bin/env python3
"""
build_offline_html.py  ·  Bundle the website into one self-contained HTML file.

Reads website/index.html and inlines every local <link rel="stylesheet"> and <script src>
(tokens.css, Leaflet CSS/JS, styles.css, all data/*.js feeds, app.js) so the file opens from
disk by double-click with no server. Online-only parts that remain: Google Fonts (falls back
to Arial) and map tiles (OpenStreetMap / CARTO / Esri).

Output: dist/inner_jakarta_offline_<YYYYMMDD>.html  (and a copy without the date suffix).
Pure stdlib. Run from the project root.
"""

import base64
import gzip
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, "website")
OUT_DIR = os.path.join(ROOT, "dist")
PORTAL = "--portal" in sys.argv   # split build for the encrypted portal: dist/sd_core.html (November feeds, no October blobs) + dist/sd_oct.js (October feeds, fetched only when FM Okt is chosen)
SLOT = "<!--IJ_OCT_SLOT-->"          # where the portal page inserts the October feeds before app.js runs


def read(rel):
    with open(os.path.join(WEB, rel), encoding="utf-8") as f:
        return f.read()


def inline_js(src):
    # a literal "</script" inside JS would end the inline block; escape it (valid inside JS strings/regex)
    return src.replace("</script", "<\\/script")


# every frozen close that can be opened from the bundle: (id of the link `per=`, archive folder, month-specific extra feeds that exist only in that close)
ARCHIVES = [("oct", "archive/2026-10", []),
            ("fmnov", "archive/2026-11", ["kpi_nov_feed", "program_daily_feed", "program_target_feed"])]
PER_JS = {a[0]: [] for a in ARCHIVES}   # portal split: raw feed scripts of each close, written to dist/sd_<id>.js
LATE = []                               # offline bundle: blobs that must run after the live month-specific feeds (right before app.js)
PERIOD_FEEDS = ["dse_visits_feed", "sellin_feed", "penjualan_feed", "demand_feed", "dse_kpi_feed", "endbal_feed", "target_feed", "dse_coverage",
                "ga_feed", "ga_site_feed", "kro_feed", "stock_feed"]     # same list as website/period_feeds.js


def same_in(name):
    """Archive ids whose copy of the feed is byte-identical to the live feed (nothing to store twice)."""
    return [aid for aid, adir, _ in ARCHIVES if same_as_live(name, adir)]


def period_block(sizes):
    """Replaces <script src="period_feeds.js">: the live feeds stay plain inline scripts that are skipped when the link says per=oct / per=fmnov and
    the file differs; each frozen close is embedded as base64 gzip blobs (offline file) or goes to its own encrypted file (portal split) and is
    unpacked by the synchronous inflate of period_inflate.js before app.js runs."""
    out = ['<script>window.IJ_BUNDLED = 1; window.IJ_BUNDLE_PERIODS = %s;%s</script>' % (json.dumps([a[0] for a in ARCHIVES]), " window.IJ_SPLIT = 1;" if PORTAL else ""),
           '<script data-src="period_feeds.js">\n%s\n</script>' % inline_js(read("period_feeds.js")),
           '<script data-src="period_inflate.js">\n%s\n</script>' % inline_js(read("period_inflate.js"))]
    for name in PERIOD_FEEDS:
        same = same_in(name)   # e.g. the GA feeds while the live GA month is the same as a close: one copy serves both periods
        out.append(live_script("data/%s.js" % name, sizes, only=None if len(same) == len(ARCHIVES) else ["nov"] + same))
        for aid, adir, _ in ARCHIVES:
            if aid in same:
                continue
            if PORTAL:
                PER_JS[aid].append(inline_js(read("%s/%s.js" % (adir, name))))
            else:
                out.append(arch_blob(aid, adir, name, sizes))
    for aid, adir, extras in ARCHIVES:   # month-specific feeds: the live copies are inline scripts later in index.html, the close replaces them just before app.js
        for name in extras:
            if PORTAL:
                PER_JS[aid].append(inline_js(read("%s/%s.js" % (adir, name))))
            else:
                LATE.append(arch_blob(aid, adir, name, sizes))
    return "\n".join(out)


def same_as_live(name, adir):
    """True when the archive file is byte-identical to the live feed."""
    def norm(t):   # the archive copy carries a "(frozen ...)" header line and its own build time; the data is what counts
        return re.sub(r'"generated_at":\s*"[^"]*"', '', t.split("\n", 1)[1] if "\n" in t else t)
    return norm(read("data/%s.js" % name)) == norm(read("%s/%s.js" % (adir, name)))


def live_script(rel, sizes, only=None):
    js = inline_js(read(rel))
    sizes.append((rel, len(js)))
    if only is None:
        return '<script data-src="%s">\n%s\n</script>' % (rel, js)
    return '<script data-src="%s">\nif (%s.indexOf(window.IJ_PER) >= 0) {\n%s\n}\n</script>' % (rel, json.dumps(only), js)


def arch_blob(aid, adir, name, sizes):
    raw = read("%s/%s.js" % (adir, name)).encode("utf-8")
    b64 = base64.b64encode(gzip.compress(raw, 9, mtime=0)).decode("ascii")
    sizes.append(("%s/%s.js (gz)" % (adir, name), len(b64)))
    return ('<script type="text/plain" id="ijper-%s-%s">%s</script>\n'
            '<script>(function () { var e = document.getElementById("ijper-%s-%s"); if (window.IJ_PER === "%s") (0, eval)(window.ijInflate(e.textContent)); e.parentNode.removeChild(e); })();</script>') % (aid, name, b64, aid, name, aid)


def main():
    html = read("index.html")
    sizes = []

    def css_repl(m):
        href = m.group(1)
        if href.startswith("http"):
            return m.group(0)
        css = read(href)
        sizes.append((href, len(css)))
        return "<style data-src=\"%s\">\n%s\n</style>" % (href, css)

    def js_repl(m):
        src = m.group(1)
        if src.startswith("http"):
            return m.group(0)
        if src == "period_feeds.js":
            return period_block(sizes)
        js = inline_js(read(src))
        sizes.append((src, len(js)))
        return "<script data-src=\"%s\">\n%s\n</script>" % (src, js)

    html = re.sub(r'<link rel="stylesheet" href="([^"]+)">', css_repl, html)
    html = re.sub(r'<script src="([^"]+)"></script>', js_repl, html)
    # data/kro_slim.js (outlets below the KRO slab = Retail) is loaded on demand by app.js through a relative <script src>, which cannot work from
    # a single file or from the portal blob; inline it before app.js so the Retail slabs and counts are filled (it defines window.KRO_SLIM)
    tag = '<script data-src="app.js">'
    assert tag in html, "app.js script tag not found"
    same = same_in("kro_slim")
    slim = [live_script("data/kro_slim.js", sizes, only=None if len(same) == len(ARCHIVES) else ["nov"] + same)]
    for aid, adir, _ in ARCHIVES:
        if aid in same:
            continue
        if PORTAL:
            PER_JS[aid].append(inline_js(read("%s/kro_slim.js" % adir)))
        else:
            slim.append(arch_blob(aid, adir, "kro_slim", sizes))
    html = html.replace(tag, "\n".join(slim + ([SLOT] if PORTAL else []) + LATE + [tag]), 1)
    stamp = date.today().strftime("%Y%m%d")
    banner = ("<!-- Inner Jakarta Supply & Demand Monitoring · offline bundle built %s from website/ at git HEAD. "
              "Open directly in a browser; no server needed. Map tiles and the Archivo font need internet. -->\n" % stamp)
    html = html.replace("<!doctype html>", "<!doctype html>\n" + banner, 1)

    os.makedirs(OUT_DIR, exist_ok=True)
    if PORTAL:
        assert SLOT in html, "slot marker missing"
        core = os.path.join(OUT_DIR, "sd_core.html")
        with open(core, "w", encoding="utf-8") as f:
            f.write(html)
        for aid, _, _ in ARCHIVES:
            pp = os.path.join(OUT_DIR, "sd_%s.js" % aid)
            with open(pp, "w", encoding="utf-8") as f:
                f.write("if (window.IJ_PER === '%s') {\n" % aid + "\n".join(PER_JS[aid]) + "\n}\n")
            print("Portal split: %s (%.1f MB)" % (pp, os.path.getsize(pp) / 1048576))
        print("Portal core: %s (%.1f MB)" % (core, os.path.getsize(core) / 1048576))
        return 0
    out = os.path.join(OUT_DIR, "inner_jakarta_offline_%s.html" % stamp)
    latest = os.path.join(OUT_DIR, "inner_jakarta_offline.html")
    for p in (out, latest):
        with open(p, "w", encoding="utf-8") as f:
            f.write(html)
    total = os.path.getsize(out)
    print("Inlined:")
    for name, n in sizes:
        print("  %-32s %8.1f KB" % (name, n / 1024))
    print("Written %s (%.1f MB) and %s" % (out, total / 1024 / 1024, latest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
