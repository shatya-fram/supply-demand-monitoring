# Daily update 17 Dec 2026

Owner instruction: run the refresh with an assessment first, then commit and publish.

## Arrived in raw/ (16 Dec 23:13 to 17 Dec 06:13)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612`: cut **D16**.
- PJP visits **16 Dec** (IM3, 3ID); ENDBAL snapshot **16 Dec**.
- No new GA file: GA stays **D13** (GA feeds identical to the publication).
- No new catalogue, whitelist or mapping file.

## Periods
- **MTD Des vs LMTD Nov**: D15 -> D16 (LMTD 1-16 Nov). Targets, KPI policy and program allocation are still November.
- **FM Nov vs FM Okt**, **FM Okt vs FM Sep**: not touched.

## Earlier days (vs 184f3fe)
- Demand D1-D15 and PJP D1-D15 identical. Sell-In D1-D15 identical except Saldo (under Rp 1 jt per brand, IM3 down, 3ID up).

## Results
- Sell-In MTD, Rp jt (LMTD): SALMO 13,245.3 (10,948.6), Voucher isi 8,648.0 (2,434.2), Starter Pack 2,386.2 (994.1; 234,482 pcs vs 88,329), Voucher blank 858.6 (756.1). 16 Dec: SALMO 1,552.4, Voucher isi 216.3, SP 223.9, blank 80.7.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 52,569.4 (38,905.9), Reload 30,488.6 (22,608.4), Voucher Injection 19,225.5 (8,889.4), CVM 9,409.9 (2,068.4), SP Injection 1,324.8 (457.2). SALMO (outside total) 135,059.0, 13,608 outlets.
- PJP 16 Dec: 8,631 planned, 8,538 executed (98.9%), 3,223 productive (37.7%). MTD stops 96.3% executed, 53.9% productive, ad-hoc 12,367; entity-day 77,359 planned, 74,647 executed (96.5%), 55,945 productive; 14,602 PJP outlets visited (97.6%).

## Data quality: 16 Dec visit export looks partial
- Productive rate 37.7% against 55-57% on the other working days of 8-15 Dec, while execution is normal (98.9%).
- The 16 Dec files were generated at 02:02-02:05 (usually about 05:00) and are much smaller: IM3 57,113 Inner Jakarta rows vs 83,890 (15 Dec) and 90,292 (14 Dec); 3ID 44,796 vs 72,687 and 77,578. Voucher pcs sold during visits 94,048 vs 172,535 on 15 Dec.
- Effect until replaced: D-1 Effective Call, MTD Effective Call and DSE compliance read low. Action: ask for a re-export of 16 Dec; the next refresh picks it up.

## Audits
- Pass: SP, GA, KRO, consistency, scorecard, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Not committed (DSO validation pending): `data/catalogues/dse_*_dec2026.csv`.
