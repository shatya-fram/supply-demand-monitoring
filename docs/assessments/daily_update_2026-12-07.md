# Daily update 7 Dec 2026

## Arrived in raw/ (6 Dec 22:39-22:42, 7 Dec 05:39)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612` and `MOBO_SALMO_202612` (6 Dec 22:39, cut **D6**); PJP visits 3, 4, 5 and 6 Dec (IM3 and 3ID; the 3 Dec files were uploaded again); ENDBAL snapshot 6 Dec (`endbal_20261206.zip`, newest snapshot only).
- **First December GA files**: `rguga_daily_outlet_inner_202612.csv` (104,288 rows: IM3 54,713, 3ID 49,575, all VALID_ID, D1-D5) and `rguga_daily_favloc_inner_202612.csv` (104,955 rows, D1-D5). GA is one day behind the other sources (D5 vs D6).
- No new file in `raw/Catalogue/`, `raw/Targets/` or the hierarchy.

## Periods
- **MTD Des vs LMTD Nov (live)**: Sell-In, Demand, PJP and ENDBAL at D6 (LMTD = Nov 1-6); GA December D1-D5 vs Nov D1-D5 (GA cut D5). The landing card 3 now carries a real Gross Add figure instead of n/a. KRO classes return to the normal GA basis. KPI November reads December GA (`ga_available` true) against the November policy and targets carried forward (labelled).
- **FM Nov vs FM Okt**: not touched (frozen; GA D30 since 4 Dec). **FM Okt vs FM Sep**: not touched.
- Targets, KPI policy and program allocation of December still use November (labelled "Desember memakai November sementara"); the program target feed and the DSE targets are unchanged.

## Fix needed for the first December GA build
- `build_ga_feed_month.py` read the month before from `rguga_daily_outlet_202611.csv`, which is now a stale partial export of the NEW layout (25,447 rows, D1-D5 of 6 Nov) while the reader still expected the OLD October layout (`ga_brand`, `outlet_id`): `KeyError: 'ga_brand'`. The reader now takes `rguga_daily_outlet_inner_<month before>.csv` (full month, new layout, ga_pairing_id VALID_ID) when it is the more complete one or the national file has the old layout. The month before is therefore the same 339,117 GA of the frozen November close (IM3 183,924, 3ID 155,193), so MTD Dec vs LMTD Nov and FM Nov use one November.
- `scripts/audit_kpi_nov.js`: the GA reconciliation used a 1% tolerance; with a small early-month base the GA of the DSE name shared by two people (SUSANTO, 243 of 22,734 = 1.07%) crossed it. The audit now requires the gap to equal the GA of shared DSE names (243, unexplained gap 0).
- `scripts/render_check.js` (Profil Outlet): a row of the same outlet without December GA (`o` absent) crashed the figure check; it now treats it as empty.

## Results (D6; GA D5)
- Sell-In MTD (outlet-bound), Rp jt (LMTD Nov 1-6): SALMO transfer 4,600.3 (3,365.2), Voucher isi 3,347.1 (766.2), Starter Pack 1,166.5 (169.6; 113,527 pcs vs 12,430), Voucher blank 243.2 (285.9). 6 Dec is a Sunday: SALMO 0.6 jt (Sundays of November were Rp 0-2 jt), not a gap.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 19,262.2 (12,185.8), Reload 10,848.9 (5,217.9), Voucher Injection 6,775.7 (2,186.3), CVM 2,088.4 (721.0), SP Injection 1,252.9 (11.3). SALMO (outside the total) 44,549.2 at D6.
- PJP D1-D6: stops planned 42,340, executed 40,704 (96.1%), productive 21,525 (52.9%), ad-hoc 6,220; entity-day planned 29,422, executed 28,380 (96.5%), productive 19,869; 14,099 of 14,829 PJP outlets visited (95.1%); 45 of 375 logins with zero execution; no missing day. 6 Dec (Sunday) 15 planned, 0 executed.
- ENDBAL snapshot 6 Dec: 213,970 rows, 28,971 outlets (28,950 master, 21 non-PJP).
- GA December D1-D5: 104,288 (IM3 54,713, 3ID 49,575) vs November D1-D5 25,434 (IM3 15,971, 3ID 9,463). The base of November 1-5 is low (about 5,000 a day); December D3-D5 are 26.8-30.9 thousand a day, level reached at the end of November.

## Audits
- Pass: SP 16/16, GA 3,467/3,467 (also `PER=fmnov`), KRO reconciles, consistency 275/275, scorecard 161/161, popups 0 missing (1,422 keys), KPI November OK, entity, DSE catalogue (272 + 103 promotor toko = 375 operators), period history 121/121, `render_check` OK for live and `PER=fmnov`.
- Warnings (not failures): SP Injection de-dup share 32.2% (30,065 of 93,266 pcs; booster ids in MOBII and MOBO, kept once, counted as performance; fails above 60%); UAR above 100% for 1 DSE (107.1%, hierarchy of 3 Nov).
- Known, not new: `PER=oct node scripts/render_check.js` fails 31 checks on program-daily (identical at earlier commits).

## Watch
- **3 Dec productive rate 36.8% (2,958 of 8,030) is unchanged after the visit files were uploaded again**; Sell-In of 3 Dec is not low (SALMO 838 jt, Voucher 392 jt), so the low share comes from the visit export itself. Ask the uploader whether the 3 Dec export is complete.
- 5 Dec Voucher isi Rp 1,558 jt in one day (daily range 295-732 jt on the other days): check bulk ids.
- GA is one day behind (D5 vs D6); GA D1 4,891 and D2 12,005 are low against D3-D5.
- December targets / KPI policy / program allocation: replace the November carry-forward when the owner sends December versions.
