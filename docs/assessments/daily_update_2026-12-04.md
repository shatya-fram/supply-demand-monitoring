# Daily update 4 Dec 2026

## Arrived in raw/ (3 Dec 22:36-22:37, 4 Dec 05:36)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612` and `MOBO_SALMO_202612` of 3 Dec 22:36 (cut D3); PJP visits 3 Dec (IM3 and 3ID); ENDBAL snapshot 3 Dec (`Stock Balance Daily Report_2026-12-04_02-03-49*.csv`, newest snapshot only).
- **Corrected GA November files** (3 Dec 22:36-22:37): `rguga_daily_outlet_inner_202611.csv` 339,117 rows (IM3 183,924, 3ID 155,193, all VALID_ID, D1-D30, D30 16,943 rows) and `rguga_daily_favloc_inner_202611.csv` 423,775 rows (D1-D30). This is the file the owner waited for: the `GA_3ID_DETAIL` source is back (the 2 Dec file had 183,924 rows, IM3 only).
- No December `rguga_*_202612` file yet; no new file in `raw/Catalogue/` or `raw/Targets/`.

## What was done
- `daily_update.py`: Sell-In, Demand (MOBO + SALMO), PJP, ENDBAL (snapshot 3 Dec, 213,391 rows, 28,928 outlets: 28,921 master, 7 non-PJP), KPI feeds at cut D3 (MTD Des vs LMTD Nov 1-3).
- GA chain by hand: GA feed November now **D30** (outlet tagging 339,117 GA rows; site feed 423,775 rows, 5,607 sites, 120 kecamatan), then KRO, Stock, program target, KPI Nov, non-PJP flags, period history (2026-11/ga cut 30).
- **November close re-frozen for GA only**: `ga_feed` and `ga_site_feed` of `data/archive/2026-11` replaced by the D30 versions (`archive_month_close.py --force` was NOT used: it would overwrite every feed of the close with December data); MANIFEST notes `ga_refrozen_at`; restaged to `website/archive/2026-11` (meta `ga_cut_day` 30). The other feeds of the close (KRO, KPI Nov, program daily, stock) keep the GA of the close day D29 (the difference is the single day D30).
- December Target, KPI policy and program allocation still use November, labelled (unchanged from 3 Dec). GA December: n/a (no file), never 0.

## Results (D3)
- PJP: planned 18,054, executed 17,527 (97.1%), productive 11,757 (entity-day); stops planned 25,854, executed 25,045 (96.9%), productive 12,735; ad-hoc 4,039; 43 of 371 operator logins with zero execution; no missing day.
- SP Injection of December: 56,720 hits, Rp 1,131.3 jt (de-dup of MOBII vs MOBO applied).
- SALMO December: 11,164 outlets, Rp 22.83 B at D3; November SALMO baseline Rp 183.98 B full month, LMTD 1-3 Rp 10.62 B.
- GA November (D30) on the corrected basis: IM3 183,924 + 3ID 155,193 in the month; previous month rebuilt: IM3 194,504, 3ID 92,765.

## Audits
- Pass: SP 16/16, GA 3,467/3,467 (also with `PER=fmnov`), KRO reconciles, consistency 275/275, scorecard 161/161, popups 0 missing (1,419 keys), KPI Nov OK ("GA of 2026-11 is not mixed into 2026-12"), entity, DSE catalogue, period history 120/120, `render_check` OK for live and `PER=fmnov`.
- Warning (not failure): UAR above 100% for 1 DSE (107.1%, hierarchy of 3 Nov).
- Known, not new: `PER=oct node scripts/render_check.js` fails 31 checks on program-daily (no day columns), identical at the previous commit; October close only.

## Watch
- December GA file (`rguga_*_202612`): rebuild the GA chain when it arrives; KPI Nov `ga_available` turns true by itself.
- Portal fix of 3 Dec (`per=fmnov` on refresh) is live; hard-refresh the portal tab once.
- `CLAUDE.md` and `scripts/build_dse_kpi_feed.py` hold the uncommitted OSA saldo change of another session and are not part of this commit.
