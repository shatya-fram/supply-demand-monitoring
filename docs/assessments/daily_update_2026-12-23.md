# Daily update 23 Dec 2026

Owner instruction: run the refresh with an assessment first, then commit and publish.

## Arrived in raw/ (22 Dec 23:10 to 23 Dec 06:10)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612`: cut **D22**.
- PJP visits **22 Dec** (IM3 92,366 and 3ID 79,669 Inner Jakarta rows, normal size) and **18 Dec** (IM3 84,566, 3ID 71,817, generated 19 Dec 06:10-06:14, normal size): the day that had no export on 22 Dec is now filled (`missing_days` empty).
- ENDBAL snapshot **22 Dec** (generated 23 Dec 05:38).
- **No new GA file**: files still end at D20; GA stays **D19** (D20, a Sunday with 7,882 GA, is held back as incomplete).
- PJP 16 Dec: still the partial export of 17 Dec 02:02 (re-export not delivered).

## Periods
- **MTD Des vs LMTD Nov**: Sell-In, Demand, PJP, ENDBAL D21 -> **D22**; PJP 18 Dec added; GA unchanged at D19. Targets, KPI policy and program allocation are still November.
- **FM Nov vs FM Okt**, **FM Okt vs FM Sep**: not touched.

## Earlier days (vs 5829017)
- Demand D1-D21 identical. GA identical. PJP D1-D17 and D19-D21 identical; 18 Dec moved from n/a to 8,425 planned, 8,112 executed (96.3%), 56.5% productive.
- Sell-In D1-D21: late revisions under Rp 0.7 jt (SALMO IM3 -0.60, 3ID +0.60; Voucher isi, blank and SP under Rp 0.25 jt).

## Results
- Sell-In MTD, Rp jt (LMTD): SALMO 16,942.7 (14,805.9), Voucher isi 11,031.2 (3,377.0), Starter Pack 3,037.8 (1,268.5; 298,675 pcs vs 113,636), Voucher blank 1,268.6 (1,139.5). 22 Dec: SALMO 708.1, Voucher isi 568.3, SP 90.5, blank 85.5.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 72,896.1 (60,262.6), Reload 40,255.9 (31,881.1), Voucher Injection 28,388.4 (14,445.0), CVM 15,012.3 (3,743.7), SP Injection 1,353.3 (664.7). SALMO (outside total) 187,309.2, 14,050 outlets.
- PJP MTD: stops 96.5% executed, 54.6% productive, ad-hoc 16,398; entity-day 106,718 planned, 103,253 executed (96.8%), 78,763 productive; 14,696 PJP outlets visited (98.2%). 22 Dec: 9,131 planned, 98.2% executed, 53.4% productive. Operators 538 (two more logins outside the master than on 22 Dec, canvassers 310).
- GA (outlet tagging) D1-19, unchanged: IOH 300,515 vs 179,926 (+67.0%); without bulk 117,852 vs 104,413 (+12.9%).

## Open
- PJP 16 Dec still partial (37.7% productive): MTD productive rate (54.6%) is a little low. Re-export requested.
- GA D20 (held) and D21-D22 to come; ENDBAL snapshots 18-20 Dec never arrived (newest used).

## Audits
- Pass: SP, GA, KRO, consistency, scorecard, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Not committed (DSO validation pending): `data/catalogues/dse_*_dec2026.csv`.
