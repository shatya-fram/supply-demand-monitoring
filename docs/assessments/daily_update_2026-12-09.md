# Daily update 9 Dec 2026

## Arrived in raw/ (8 Dec 22:56-23:00, 9 Dec 05:56)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612` (cut **D8**; 3ID ids still padded with leading zeros, handled since 8 Dec); PJP visits 8 Dec (IM3 and 3ID); ENDBAL snapshot 8 Dec; GA December tagging and Fav Locs (**D1-D7**).
- No new file in `raw/Catalogue/` or `raw/Targets/`.

## Periods
- **MTD Des vs LMTD Nov**: Sell-In, Demand, PJP, ENDBAL D8 (LMTD Nov 1-8); GA D7. Targets, KPI policy and program allocation still November (labelled).
- **FM Nov vs FM Okt** and **FM Okt vs FM Sep**: not touched.

## No revision of earlier days
- Sell-In D1-D7 (all 8 category x brand lines), Demand D1-D7 (all 6 categories) and the PJP daily figures D1-D7 are identical to the 8 Dec publication.

## Results (D8; GA D7)
- Sell-In MTD (outlet-bound), Rp jt (LMTD): SALMO 6,875.2 (4,541.2), Voucher isi 4,408.0 (1,044.5), Starter Pack 1,515.6 (402.5; 148,252 pcs vs 34,978), Voucher blank 346.1 (360.2). 8 Dec: SALMO 695.0, Voucher isi 422.4, SP 147.4, blank 50.3.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 25,956.7 (17,120.2), Reload 15,630.4 (8,058.3), Voucher Injection 8,889.0 (3,420.4), CVM 3,334.6 (934.3), SP Injection 1,286.6 (403.6). SALMO (outside total) 65,301.0, 12,642 outlets.
- PJP 8 Dec: 7,937 planned, 7,493 executed (94.4%), 56.3% productive. MTD stops 95.6% executed, 54.0% productive, ad-hoc 7,803; entity-day 40,680 planned, 38,967 executed (95.8%), 28,078 productive; 14,159 of 14,829 PJP outlets visited (95.5%).
- Operators 502 (228 promotor); zero execution 101 (139 yesterday: new promotor logins start executing).
- ENDBAL snapshot 8 Dec: 214,396 rows, 28,972 outlets (28,950 master, 22 non-PJP).

## GA December D1-D7
- Tagging 161,451 (IM3 98,686, 3ID 62,765) vs November D1-D7 49,038: +229% with bulk. Bulk (>= 150 GA per outlet-day) 121,972 (76%) vs 15,634 (32%). **Without bulk 39,479 vs 33,404 = +18.2%** (8 Dec note: +8.8% at D6; November D7 is mostly bulk, which lifts the November base).
- 7 Dec: 24,050 GA, 15,783 bulk. Tagging days D1-D6 unchanged from yesterday's file.
- Fav Locs 6 Dec is now filled (20,908 rows; 11,417 yesterday), confirming it was incomplete.

## Audits
- Pass: SP 16/16, GA 3,467/3,467, KRO reconciles, consistency 275/275, scorecard 161/161, popups 0 missing, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Warnings: SP Injection de-dup share 38.7% (41,060 of 106,058 pcs); UAR above 100% for 1 DSE (107.1%).
- Known, not new: `PER=oct` program-daily render failures.

## Watch
- 3 Dec productive rate 36.8% still unexplained.
- December targets / KPI policy / program allocation still the November carry-forward.
