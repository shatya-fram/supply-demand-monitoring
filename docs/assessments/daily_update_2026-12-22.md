# Daily update 22 Dec 2026

Owner instruction: run the refresh with an assessment first, then commit and publish. Four days since the last refresh (18 Dec).

## Arrived in raw/ (22 Dec 01:04 to 08:06)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612`: cut **D21**.
- PJP visits **19, 20 (Sunday, small) and 21 Dec**. **18 Dec has no export** (flagged missing, shown n/a, never zero; `dseVisitsFeed.metadata.missing_days`). PJP 16 Dec still the partial export of 17 Dec 02:02 (re-export not delivered).
- ENDBAL snapshot **21 Dec** (generated 22 Dec 03:31); snapshots of 18-20 Dec never arrived.
- GA: `rguga_daily_outlet_inner_202612.csv` and `rguga_daily_favloc_inner_202612.csv` extended to **D20**.
- No new catalogue, whitelist or mapping file.

## Periods
- **MTD Des vs LMTD Nov**: Sell-In, Demand, PJP, ENDBAL D17 -> **D21**; GA D13 -> **D19** (D20, a Sunday with 7,882 GA, 50% of the average day, is held back as incomplete by the builder rule; D21 not in the file). Targets, KPI policy and program allocation are still November.
- **FM Nov vs FM Okt**, **FM Okt vs FM Sep**: not touched.

## Two tool faults found and fixed (not data faults)
- `im3_visit_dse_202612__19_19_1.zip` (copy suffix `_1`) did not match the file-name pattern, so PJP 19 Dec was built from 3ID only (3,923 planned, 22.4% productive). `VISIT_RE` (`daily_update.py`) and `VISIT_ZIP_RE` (`generate_dse_visits_feed.py`) now accept `_<n>`; exact copies are still folded by md5. PJP 19 Dec now 8,912 planned, 95.5% executed, 58.1% productive.
- `daily_update.py` ran the GA step only when a `Daily_RGUGA_OUTLET_*.xlsb` existed, so after the month roll GA was never rebuilt by the runner (it was built by hand on 16 Dec). The gate now also accepts `rguga_daily_outlet_inner_<YYYYMM>.csv`. The days 17-18 Dec had no new GA file, so those publications were not affected.

## Earlier days (vs 670195e)
- Demand D1-D17 identical. PJP D1-D17 identical. Sell-In D1-D17: late revisions under Rp 0.4 jt (Starter Pack IM3 -0.19, 3ID +0.18; Voucher isi IM3 +0.37, 3ID -0.38).
- GA D1-D13: 3ID differs by 1 to 4 GA on seven days (late file revision); November unchanged.

## Results
- Sell-In MTD, Rp jt (LMTD): SALMO 16,234.6 (14,804.1), Voucher isi 10,462.9 (3,377.0), Starter Pack 2,947.3 (1,268.5; 289,663 pcs vs 113,636), Voucher blank 1,183.1 (1,139.5). 21 Dec: SALMO 782.7, Voucher isi 719.0, SP 138.1, blank 88.0.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 69,437.7 (57,082.0), Reload 38,077.6 (30,344.7), Voucher Injection 26,822.2 (14,276.1), CVM 13,951.5 (3,561.2), SP Injection 1,350.9 (664.0). SALMO (outside total) 179,799.2, 13,942 outlets.
- PJP MTD: stops 96.4% executed, 54.5% productive, ad-hoc 15,222; entity-day 95,349 planned, 92,143 executed (96.6%), 70,032 productive; 14,667 PJP outlets visited (98.1%). Per day: 19 Dec 8,912 / 95.5% / 58.1%; 20 Dec (Sunday) 459 planned; 21 Dec 9,079 planned, 97.2% executed, 54.7% productive.
- GA (outlet tagging) D1-19: IM3 193,443 vs 101,317 (+90.9%); 3ID 107,072 vs 78,609 (+36.2%); **IOH 300,515 vs 179,926 (+67.0%)**. Bulk (>= 150 per outlet-brand-day) is 182,663 of 300,515 (61%) in December and 75,513 of 179,926 (42%) in November; without bulk 117,852 vs 104,413 (+12.9%). Bulk stays counted (owner rule). Site basis (Fav Locs) to D19: 372,882 GA.

## Open
- PJP 16 Dec still partial (37.7% productive) and 18 Dec missing: MTD productive rate (54.5%) is a little low. Re-export of 16 Dec requested; 18 Dec needs an export.
- ENDBAL snapshots 18-20 Dec missing (the feed uses the newest, 21 Dec).
- GA D20 (held) and D21 to come.

## Audits
- Pass: SP, GA, KRO, consistency, scorecard, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Not committed (DSO validation pending): `data/catalogues/dse_*_dec2026.csv`.
