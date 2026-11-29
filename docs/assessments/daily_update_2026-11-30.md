# Daily update 30 Nov 2026

## Arrived in raw/ (29 Nov 22:58-22:59, 30 Nov 05:59)
- MOBII, MOBO (`DAILY_DATA_MOBO_202611.xlsb`) and MOBO_SALMO of 29 Nov 22:58 (cut D29); PJP visits 27, 28 and 29 Nov (IM3 and 3ID); ENDBAL snapshot 29 Nov (`endbal_20261129.zip`, Stock Balance Daily Report 30 Nov).
- GA by Outlet and Fav Locs: no new file (still 26 Nov 07:13, D1-D25 in the files); both GA feeds stay cut at D24, now five days behind Sell-In / Demand / PJP. GA chain run by hand (`daily_update.py` still does not detect the GA files): GA, GA site, KRO, Stock, program target, KPI November, non-PJP flags, period history.
- No new file in `raw/Catalogue/` or `raw/Targets/`.

## Results (Sell-In, Demand, PJP, ENDBAL at D29; GA at D24)
- Sell-In MTD (outlet-bound): SP Rp 1,830.2 jt (LMTD 1-29 Rp 3,114.8 jt, includes the bulk 3ID SH254705 Panda Cell of October), Voucher fisik Rp 6,550.2 jt (LMTD Rp 5,540.5 jt), Voucher bulk Rp 1,589.5 jt (LMTD Rp 837.7 jt), SALMO Rp 21,404.9 jt (LMTD Rp 19,957.0 jt).
- Demand: the CVM sheet again held 52,034 rows identical to RECARGE (Rp 31.7 B), removed as before.
- PJP: planned 205,983, executed 198,245 (96.2%), productive 113,835 (57.4% of executed), ad-hoc 24,210; 14,756 of 14,829 PJP outlets visited this month. Last days: 27 Nov 97.1% / 57.3%, 28 Nov (Sat) 96.6% / 56.0%, 29 Nov (Sun) 15 planned and 0 executed (Sunday, like 22 Nov, not a gap). 1 Nov stays "n/a". 24 of 482 operator logins have zero execution.
- ENDBAL snapshot 29 Nov: 211,278 rows, 28,928 outlets (28,921 master, 7 non-PJP).
- GA unchanged: tagging and Fav Locs D1-D24.

## Audits
- Pass: consistency 278/278, scorecard 163/163, GA 3,467/3,467, KRO reconciles, KPI November OK, SP 16/16, period history 96/96, DSE catalogue, entity, popups 0 missing, render_check OK.
- Warnings (not failures): SP Injection de-dup share 37.0% (41,387 of 111,907 pcs; was 35.9% on 28 Nov, 27.0% on 26 Nov: booster ids recorded in MOBII and MOBO, kept once, counted as performance; fails only above 60%); UAR above 100% for 1 DSE (107.1%, hierarchy of 3 Nov).

## Watch
- GA is five days behind (D24 vs D29); the November GA close needs the next GA file.
- 1 Dec month roll: the next refresh with December files archives November (`daily_update.py` month roll); GA builder is not month-aware beyond the roll described in `ga_nov_scan_assessment.md` §6.
- `CLAUDE.md` and `build_dse_kpi_feed.py` still hold the uncommitted OSA saldo change of another session; the KPI feed rebuilt here uses it.
