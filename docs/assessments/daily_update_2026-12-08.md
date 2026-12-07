# Daily update 8 Dec 2026

## Arrived in raw/ (7 Dec 23:02-23:07, 8 Dec 06:03)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612` (cut **D7**); PJP visits 7 Dec (IM3 and 3ID); ENDBAL snapshot 7 Dec; GA December tagging and Fav Locs (**D1-D6**).
- No new file in `raw/Catalogue/` or `raw/Targets/`.

## Data defect found and fixed: 3ID ids padded with leading zeros
- Today's MOBII (SP 766, Voucher 2,675, SALMO 3,436 ids) and MOBO_SALMO (4,715 ids) write 3ID ids as `00002281`; the territory master stores them without leading zeros (no master id starts with 0). November's SALMO has none.
- Effect before the fix (first build of today, never committed or published): Sell-In silently dropped those rows (3ID Voucher isi D1-6 Rp 394 jt instead of Rp 2,470 jt); Demand moved Saldo Mobo to 4,721 non-PJP ids (SAL non-PJP D1-6 Rp 2.3 B to Rp 8.6 B); SP Injection de-duplication share fell from 32% to 16% (padded MOBII ids no longer met MOBO ids).
- Fix: `norm_id` of `build_penjualan_feed.py` and `build_demand_feed.py` strips leading zeros of all-digit ids (as `build_ga_feed_month.py` already does).
- Proof: after the fix Sell-In D1-6 equals yesterday's published figures **exactly** on all 8 lines (SP, Voucher isi, Voucher blank, SALMO x IM3, 3ID) and SAL demand D1-6 is identical (PJP Rp 42.25 B, non-PJP Rp 2.30 B). `daily_update.py`, GA chain and audits rerun.
- Ask the uploader to keep one id format; the app now accepts both.

## Periods
- **MTD Des vs LMTD Nov**: Sell-In, Demand, PJP, ENDBAL D7 (LMTD Nov 1-7); GA D6. Targets, KPI policy and program allocation still November (labelled).
- **FM Nov vs FM Okt** and **FM Okt vs FM Sep**: not touched.

## Results (D7; GA D6)
- Sell-In MTD (outlet-bound), Rp jt (LMTD): SALMO 6,180.2 (4,540.9), Voucher isi 3,985.6 (1,039.9), Starter Pack 1,368.2 (383.4; 133,653 pcs vs 33,512), Voucher blank 295.8 (360.2). 7 Dec: SALMO 1,579.9, Voucher isi 638.5, SP 201.7, blank 52.5.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 23,083.4 (14,853.6), Reload 13,667.6 (6,639.4), Voucher Injection 8,060.8 (3,168.9), CVM 2,665.8 (835.0), SP Injection 1,262.7 (402.7). SALMO (outside total) 56,449.1, 12,389 outlets.
- PJP 7 Dec: 8,543 planned, 8,036 executed (94.1%), 57.8% productive. MTD stops 95.8% executed, 53.7% productive, ad-hoc 7,184; entity-day 35,310 planned, 33,907 executed (96.0%), 24,144 productive; 14,145 of 14,829 PJP outlets visited (95.4%).
- **126 new promotor logins (`PRJAYAIN10xx`) with beat plans** appeared on 7 Dec: operators 375 -> 501, zero execution 45 -> 139. Promotors are outside the PJP measures, so PJP rates are unaffected; confirm they are real new promotors.
- ENDBAL snapshot 7 Dec: 214,030 rows, 28,971 outlets (28,950 master, 21 non-PJP).

## GA December D1-D6: dominated by bulk
- Tagging 137,401 (IM3 83,031, 3ID 54,370) vs November D1-D6 36,233. Bulk (outlet with >= 150 GA in one day): 106,189 (77%) vs 7,548 (21%). **Without bulk: 31,212 vs 28,685 = +8.8%; with bulk +279%.** 6 Dec: 27,882 of 33,110 is bulk. Largest D1-6: Khusnul Cell (MC-Pancoran) 16,381, Roni Cell (MC-Tambun) 10,059, Seven Cell (MC-Bekasi Utara) 9,553, Kilat Cell (MC-Tanah Abang) 8,772; the six largest have no DSE (non-PJP). Bulk stays counted as performance (standing rule).
- Correction to the 7 Dec note: it did not say that most of the D3-D5 level was bulk.
- Fav Locs 6 Dec has 11,417 rows against 33,110 in tagging: likely incomplete, so the location basis reads low for D6.

## Test fix
- `scripts/render_check.js`: the KRO whitelist test took row 10 of the feed, which can be a non-PJP row without a brand id; it now takes the first row with a brand id.

## Audits
- Pass: SP 16/16, GA 3,467/3,467, KRO reconciles, consistency 275/275, scorecard 161/161, popups 0 missing (1,422 keys), KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Warnings: SP Injection de-dup share 35.5% (35,060 of 98,793 pcs); UAR above 100% for 1 DSE (107.1%).
- Known, not new: `PER=oct` program-daily render failures.

## Watch
- 3 Dec productive rate 36.8% still unexplained.
- December targets / KPI policy / program allocation still the November carry-forward.
