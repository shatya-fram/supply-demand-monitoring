# Daily update 24 Dec 2026

Owner instruction: run the refresh with an assessment first, then commit and publish.

## Arrived in raw/ (23 Dec 02:34 to 24 Dec 09:37)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612`: cut **D23**.
- ENDBAL snapshot **23 Dec** (generated 24 Dec 05:38).
- PJP visit files named `23_23`: **not usable, held out of the build** (see below).
- No new GA file (still ends at D20; GA stays D19). PJP 16 Dec still the partial export of 17 Dec.

## PJP 23 Dec held out (data fault)
- `im3_visit_dse_202612__23_23.zip` is named 23 Dec but its PERIOD is **24 Dec** (generated 24 Dec 09:21), with only 8,066 Inner Jakarta rows (a morning snapshot of 24 Dec). IM3 for 23 Dec does not exist.
- `3id_visit_dse_202612__23_23.zip` is a normal 23 Dec file (80,299 rows), but on its own would show 23 Dec at about half of the real planned count (4,180 planned, 18.5% productive) because IM3 is missing.
- Both files are held out with the new `VISIT_EXCLUDE` switch of `daily_update.py` (file names, comma separated); the raw files are untouched. PJP stays at **D22**; 23 Dec is not shown as zero (no data). When a correct IM3 23 Dec export arrives (named 23_23, PERIOD 23 Dec), run the refresh without `VISIT_EXCLUDE`.

## Periods
- **MTD Des vs LMTD Nov**: Sell-In, Demand, ENDBAL D22 -> **D23**; PJP stays **D22** (23 Dec held); GA stays D19. Targets, KPI policy and program allocation are still November.
- **FM Nov vs FM Okt**, **FM Okt vs FM Sep**: not touched.
- KPI November feed (`kpi_nov_feed.js`) is **not part of this commit**: another session is changing the KPI December logic in the working folder, so the published KPI feed stays the one of 23 Dec until that work lands.

## Earlier days (vs 7286a40)
- Demand D1-D22 identical. GA identical. PJP D1-D22 identical.
- Sell-In D1-D22: late revisions under Rp 0.1 jt (Starter Pack IM3 +0.05, Voucher isi IM3 +0.08, 3ID -0.09).

## Results
- Sell-In MTD, Rp jt (LMTD): SALMO 17,666.9 (15,767.9), Voucher isi 11,719.5 (3,560.4), Starter Pack 3,076.4 (1,334.7; 302,204 pcs vs 119,882), Voucher blank 1,350.8 (1,204.3). 23 Dec: SALMO 724.2, Voucher isi 688.3, blank 82.2, SP 38.5.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 75,943.9 (62,985.6), Reload 43,198.3 (33,977.4), Voucher Injection 29,658.5 (15,525.3), CVM 16,003.0 (3,959.3), SP Injection 1,356.4 (697.3). SALMO (outside total) 197,847.2, 14,145 outlets.
- PJP MTD (D1-22, unchanged): stops 96.5% executed, 54.6% productive, ad-hoc 16,398; entity-day 106,718 planned, 103,253 executed (96.8%), 78,763 productive; 14,696 PJP outlets visited (98.2%).
- GA (outlet tagging) D1-19, unchanged: IOH 300,515 vs 179,926 (+67.0%); without bulk 117,852 vs 104,413 (+12.9%).

## Open
- IM3 PJP 23 Dec (correct export) and 24 Dec; PJP 16 Dec re-export (37.7% productive).
- GA D20 (held) onward; ENDBAL snapshots 18-20 Dec never arrived.

## Audits
- Pass: SP, GA, KRO, consistency, scorecard, popups, KPI November (committed version), entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Not committed: `data/catalogues/dse_*_dec2026.csv` (DSO validation) and the KPI December files of the other session.
