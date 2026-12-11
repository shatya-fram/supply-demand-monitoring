# Daily update 11 Dec 2026

## Arrived in raw/ (11 Dec 00:59-01:05 and 08:00)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612` (cut **D10**); PJP visits 9 and 10 Dec (IM3, 3ID); ENDBAL snapshot 10 Dec; GA December tagging and Fav Locs (**D1-D9**).
- No new file in `raw/Catalogue/` or `raw/Targets/`.

## Periods
- **MTD Des vs LMTD Nov**: Sell-In, Demand, PJP D10 (LMTD Nov 1-10); GA D9; ENDBAL 10 Dec. Targets, KPI policy and program allocation still November.
- **FM Nov vs FM Okt** and **FM Okt vs FM Sep**: not touched.

## Earlier days
- Sell-In D1-D8: voucher and saldo identical; Starter Pack differs by Rp 0.1 jt per brand (source revision). Demand D1-D8 (all 6 categories) and PJP daily D1-D8 identical.

## Results
- Sell-In MTD, Rp jt (LMTD): SALMO 8,826.9 (6,003.5), Voucher isi 5,184.9 (1,519.3), Starter Pack 1,649.8 (517.2; 161,521 pcs vs 45,955), Voucher blank 475.6 (458.7).
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 32,009.6 (21,334.6), Reload 19,803.2 (10,517.1), Voucher Injection 10,473.2 (4,673.3), CVM 4,627.1 (1,170.4), SP Injection 1,297.9 (446.6). SALMO (outside total) 80,246.2, 13,087 outlets.
- PJP 9 Dec: 7,871 planned, 7,675 executed (97.5%), 54.4% productive. 10 Dec: 8,005 / 7,853 (98.1%), 56.0%. MTD stops 96.1% executed, 54.3% productive, ad-hoc 8,899; entity-day 51,551 planned, 49,605 executed (96.2%), 36,100 productive; 14,516 PJP outlets visited (97.9%).
- GA tagging D1-D9: 204,173 (IM3 124,365, 3ID 79,808) vs November D1-D9 67,339: +203% with bulk. Bulk (>= 150 GA per outlet-day) 148,263 (73%). **Without bulk 55,910 vs 47,727 = +17.1%**. D1-D7 daily counts identical; D8 now complete (22,905).
- GA Fav Locs: 226,799 rows D1-D9; D1-D7 revised from 177,851 to 187,723 (late rows at source).

## New operator logins
- The visits feed has 64 operators not seen before (502 -> 566), none in the master, none promotor, mostly numeric logins `26130539..` / `26130540..` / `26130541..`; 1,597 planned stops, 1,442 executed. They are counted in totals as "login belum terpetakan", not as DSE. **Needs a hierarchy update from the data owner.**

## Code
- `scripts/audit_scorecard.js`: the "login belum terpetakan" check now counts logins with a planned outlet-day, as the app does. `DSEIN1293ID` has 14 stops, all at Hybrid outlets credited to the IM3 login, so it has 0 planned outlet-days.

## Audits
- Pass: SP 16/16, GA 3,467/3,467, KRO, consistency 275/275, scorecard 163/163, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Warnings: SP Injection de-dup share 38.5%; UAR above 100% for 1 DSE (107.1%).
