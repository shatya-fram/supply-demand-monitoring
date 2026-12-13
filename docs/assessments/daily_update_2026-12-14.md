# Daily update 14 Dec 2026

Owner instruction (14 Dec): commit and publish as finished, although Visit PJP, End Balance and GA are not yet complete.

## Arrived in raw/ (13 Dec 22:46)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612` (cut **D13**; copies also sit in `raw/MOBI VISIT DSE`, same size).
- **No new PJP visit file** (newest is 11 Dec, 53 h old), **no new ENDBAL** (snapshot 11 Dec), **no new GA** file.
- The GA MSISDN CSVs (`rguga_daily_outlet_inner_202611/202612.csv`, `rguga_daily_favloc_inner_202611/202612.csv`) are **no longer in `raw/GA`** (only the 202612 xlsb and the stale national 202611 CSV remain), so `build_ga_feed.py` and `build_ga_site_feed.py` could not run. The GA feeds were not touched and stay as published (D9).

## Periods
- **MTD Des vs LMTD Nov**: Sell-In and Demand D13 (LMTD Nov 1-13). PJP stays D11, ENDBAL 11 Dec, GA D9. Feeds built on GA (KRO, KPI Nov, program target, stock, non-PJP flags, period history) were rebuilt on the D9 GA with the new Sell-In and Demand. Targets, KPI policy, program allocation still November.
- **FM Nov vs FM Okt** and **FM Okt vs FM Sep**: not touched.

## Earlier days
- Sell-In D1-D11 (all 8 category x brand lines) and Demand D1-D11 (all 6 categories) identical to the 12 Dec publication. PJP daily D1-D11 unchanged.

## Results (Sell-In and Demand D13; PJP D11; ENDBAL 11 Dec; GA D9)
- Sell-In MTD, Rp jt (LMTD): SALMO 10,258.0 (9,349.8), Voucher isi 6,739.3 (2,059.3), Starter Pack 1,835.2 (722.3; 180,010 pcs vs 64,776), Voucher blank 613.8 (620.5). 12 Dec: SALMO 820.0, Voucher isi 399.9, SP 131.8; 13 Dec (Sunday): SALMO 3.3, Voucher isi 237.7, SP 0.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 42,271.2 (28,782.1), Reload 24,951.7 (15,222.6), Voucher Injection 14,471.0 (6,891.1), CVM 6,737.0 (1,566.0), SP Injection 1,305.2 (453.2). SALMO (outside total) 104,333.3, 13,367 outlets.
- The LMTD base moved because LMTD Nov now covers days 1-13 (11 Nov onwards were slow), so growth percentages are not comparable with 12 Dec.

## Not complete (waiting for the uploaders)
- PJP visits 12 and 13 Dec (not in `raw/`), ENDBAL 12-13 Dec, GA D10-D13 and the GA MSISDN CSVs (removed from `raw/GA`; please re-upload).

## Audits
- Pass: SP 16/16, GA 3,467/3,467, KRO, consistency 275/275, scorecard 163/163, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Warnings: SP Injection de-dup share 42.3% (48,431 of 114,537 pcs); UAR above 100% for 1 DSE (107.1%). No code change.
