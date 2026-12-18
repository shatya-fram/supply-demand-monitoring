# Daily update 18 Dec 2026

Owner instruction: run the refresh with an assessment first, then commit and publish.

## Arrived in raw/ (18 Dec 00:59 to 08:01)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612`: cut **D17**.
- PJP visits **17 Dec** (IM3 88,716 and 3ID 75,627 Inner Jakarta rows, normal size). The two zips were saved in the `ENDBAL` folder; the runner finds PJP files in any sub-folder, so they are read.
- ENDBAL snapshot **17 Dec** (report generated 18 Dec 07:25).
- **No re-export of PJP 16 Dec**: the file is still the one generated 17 Dec 02:02 (partial).
- No new GA file: GA stays **D13** (GA feeds identical to the publication). No new catalogue, whitelist or mapping file.

## Periods
- **MTD Des vs LMTD Nov**: D16 -> D17 (LMTD 1-17 Nov). Targets, KPI policy and program allocation are still November.
- **FM Nov vs FM Okt**, **FM Okt vs FM Sep**: not touched.

## Earlier days (vs d5f8f2c)
- Demand D1-D16 identical; PJP D1-D16 identical (16 Dec still partial); Sell-In D1-D16 identical except small Voucher revisions (isi IM3 -0.35 jt, 3ID +0.34 jt; blank IM3 +0.09 jt, 3ID -0.09 jt).

## Results
- Sell-In MTD, Rp jt (LMTD): SALMO 13,927.4 (12,072.1), Voucher isi 8,882.0 (2,593.8), Starter Pack 2,565.7 (1,027.0; 252,284 pcs vs 90,889), Voucher blank 933.5 (831.7). 17 Dec: SALMO 682.1, Voucher isi 234.0, SP 179.4, blank 74.9.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 56,465.2 (42,402.4), Reload 31,928.5 (25,280.9), Voucher Injection 20,119.2 (9,937.5), CVM 10,273.0 (2,255.8), SP Injection 1,328.7 (459.5). SALMO (outside total) 143,344.7, 13,717 outlets.
- PJP 17 Dec: 9,057 planned, 8,834 executed (97.5%), 59.4% productive. MTD stops 96.4% executed, 54.3% productive, ad-hoc 13,283; entity-day 83,347 planned, 80,519 executed (96.6%), 60,851 productive; 14,636 PJP outlets visited (97.8%).

## Open
- **PJP 16 Dec still partial** (37.7% productive vs 55-59% on other days; file about 30% smaller): it pulls the MTD productive rate down (54.3%). Re-export requested.
- GA files of 14 Dec onward are still to come (cut D13).

## Audits
- Pass: SP, GA, KRO, consistency, scorecard, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Not committed (DSO validation pending): `data/catalogues/dse_*_dec2026.csv`.
