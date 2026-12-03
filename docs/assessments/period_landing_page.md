# Period landing page and period pairs (2 Dec 2026)

Owner request (2 Dec 2026): before December starts, a **landing page in front of the Supply & Demand Monitoring menu** where the user picks the
period to compare. Months said to be available: Full Month September, October, November, LMTD November and MTD December. Pairs to offer:

1. FM Oktober vs FM September
2. FM November vs FM Oktober
3. MTD Desember vs LMTD (written "LMTD DEC"; read as **LMTD November**, the month before, same number of days)

## 1. Data assessment (the gate, before any code)

| Pair | Source | State on 2 Dec 2026 |
|---|---|---|
| FM Okt vs FM Sep | frozen October close, `data/archive/2026-10` → `website/archive/2026-10` | **ready** (since 4 Nov; the September month is the baseline inside it, there is no stand-alone September report) |
| FM Nov vs FM Okt | live feeds are the November close (Sell-In, Demand, PJP, ENDBAL to **30 Nov**, GA to **D29**) | **ready after freezing**: `archive_month_close.py 2026-11` → `data/archive/2026-11` (20 files, 13.9 MB gz) → `stage_period_archive.py 2026-11` → `website/archive/2026-11` (72.9 MB plain) |
| MTD Des vs LMTD Nov | live feeds of December | **not available**: `raw/` holds no `*202612*` file (newest MOBII / MOBO / SALMO are `202611`, newest PJP `__30_30`, newest ENDBAL snapshot 30 Nov, newest GA `rguga_*_202611`). Owner decision (2 Dec 2026): until December exists the card is **active and shows the latest live pair (MTD Nov vs LMTD Okt, cut 30 Nov)**, labelled "Sementara"; it turns into MTD Des vs LMTD Nov by itself |

Statement to confirm with the data owner: **MTD Desember data is not in `raw/`.** After the first December upload run `python3 scripts/daily_update.py`; it rolls the month by file name, the live feeds become December vs the November LMTD and the third card turns on (it tests the cut month of the live `PENJUALAN_FEED`, no code change).

Caveats of the frozen November close: GA stops at D29 (the 30 Nov GA file is not in `raw/`), so the November GA total is 29 days; the card says so. If the file arrives before December data is built, re-freeze with `python3 scripts/archive_month_close.py 2026-11 --force` and re-stage.

## 2. How it works

- `website/period_feeds.js` now holds a registry of frozen closes (`oct`, `fmnov`) and reads `per=` from the link: no key = live pair, `per=oct`, `per=fmnov`. It writes the feed script tags from `data/` or `archive/<month>/` and loads the small `archive/<month>/meta.js` of every close (cut days of Sell-In, Demand, PJP, GA, ENDBAL, written by `stage_period_archive.py`) so the landing page can show coverage without loading the archives.
- `website/period_extras.js` swaps three month-specific feeds for the frozen copies when `per=fmnov`: `kpi_nov_feed`, `program_daily_feed`, `program_target_feed` (KPI & Insentif, Program Harian / Target), so the November close does not change when December feeds replace them. The October close has none of them (its views keep the "current period only" notes).
- `app.js`: view `home` (`viewHome`, `plCards`), the header selector `Periode` (`perToggleRender`: one entry per available pair, plus **🏠 Halaman periode**), `IJ_SET_PERIOD(period, view)` (with a view it opens that view without filters), `rtBuild` writes `per=<id>` for any archive, and an empty or unknown link opens `#/home`. Links that carry a view (portal deep links, shared links) open that view directly, so nothing already shared breaks.
- Landing layout: no sidebar, header or filters (`body.landing`), three cards with status, coverage (cut per source, GA lag in red) and the rules of that period. Card 3 shows the latest live pair ("Sementara · data terbaru") until the live cut month is December.
- `scripts/feed_dir.js`: `PER=oct|fmnov` for `render_check.js` and the audits. `scripts/archive_month_close.py` also freezes the three month-specific feeds.

## 3. Known limits

- **Offline bundle and portal**: only the October archive is embedded (`IJ_BUNDLE_PERIODS = ['oct']`); the bundle falls back to live feeds for `per=fmnov` and the card is disabled there ("Belum termasuk di versi offline / portal ini"). Embedding a second archive needs a second encrypted payload in `portal/build.mjs` and a period message in `portal/site/index.html` (the sd.bin limit of 25 MiB is already 22.6 MiB used). Until then the portal's own live pair (MTD Nov vs LMTD Okt, cut 30 Nov) carries the same November figures, and after the December roll the November close is reachable on the public site only.
- Not swapped, current in every period: territory master, map, catalogues, DSE flags, Vanguard, Review Periode.
- The November close keeps the November rules (Effective Call Rp 75 K Hybrid, denominator outlets visited, November targets); the October close keeps its own.

## Addendum 3 Dec 2026: the November close inside the portal and the offline file
- `scripts/build_offline_html.py` now knows every frozen close (`ARCHIVES`: `oct` = archive/2026-10, `fmnov` = archive/2026-11 with the month-specific `kpi_nov_feed`, `program_daily_feed`, `program_target_feed`) and sets `IJ_BUNDLE_PERIODS = ["oct","fmnov"]`. A feed that is byte-identical to the live one is stored once. `--portal` writes `dist/sd_core.html` (live) plus `dist/sd_oct.js` and `dist/sd_fmnov.js` (about 12.1 and 10.4 MiB gzipped, core 13.7 MiB, all under the 25 MiB Pages cap).
- `portal/build.mjs` encrypts each close as `content/sd_<id>.<hash>.bin` (deterministic IV, content-named, cached by the browser) and lists them in `config.json` `sdPer` (`sdOct` stays for old pages); `portal/site/index.html` fetches the file of the chosen period (`PER_LABEL`, `perBytes`) and inserts it at the slot before `app.js`.
- `scripts/verify_portal_alignment.js` compares the `fmnov` close too (value by value against `archive/2026-11`).
- A re-frozen November close (GA D30 on the corrected basis) only needs `archive_month_close.py 2026-11 --force`, `stage_period_archive.py 2026-11` and a publish: the new hash is picked up through `config.json`.
