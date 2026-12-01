# Daily update 1 Dec 2026

## Arrived in raw/ (1 Dec 01:19, 08:19)
- MOBII, MOBO (`DAILY_DATA_MOBO_202611.xlsb`) and MOBO_SALMO of 1 Dec 01:19 (cut D30, the November close); PJP visits 30 Nov (IM3 and 3ID); ENDBAL snapshot 30 Nov (`endbal_20261130.zip`).
- No December (`202612`) file yet, so no month roll: the feeds still carry November (D30). The roll (archive of November, `data/archive/2026-11`) happens when the first December MOBII / MOBO file arrives; November is not frozen yet.
- GA by Outlet and Fav Locs: no new file (30 Nov 04:44, D1-D29); both GA feeds stay cut at D29, one day behind the other sources, so the GA November close (D30) is still missing. GA chain run by hand (`daily_update.py` still does not detect the GA files).
- No new file in `raw/Catalogue/` or `raw/Targets/`.

## Results (Sell-In, Demand, PJP, ENDBAL at D30; GA at D29)
- Sell-In MTD (outlet-bound): SP Rp 1,884.7 jt (LMTD 1-30 Rp 3,299.4 jt, includes the bulk 3ID SH254705 Panda Cell of October), Voucher fisik Rp 6,977.6 jt (LMTD Rp 6,200.9 jt), Voucher bulk Rp 1,655.6 jt (LMTD Rp 896.6 jt), SALMO Rp 22,415.2 jt (LMTD Rp 21,926.1 jt).
- PJP: planned 215,030, executed 206,881 (96.2%), productive 118,464 (57.3% of executed), ad-hoc 25,364; 14,756 of 14,829 PJP outlets visited in November. **30 Nov (Mon): 9,047 planned, 8,636 executed (95.5%), 53.6% productive**, the lowest productive day of the month (28 Nov 56.0%); 29 Nov (Sun) 15 planned, 0 executed (Sunday). 1 Nov stays "n/a". 23 of 482 operator logins have zero execution.
- ENDBAL snapshot 30 Nov: 211,338 rows, 28,928 outlets (28,921 master, 7 non-PJP).
- GA: tagging and Fav Locs D1-D29 (site feed 394,142 GA, 5,598 sites).

## Audits
- Pass: consistency 278/278, scorecard 163/163, GA 3,467/3,467, KRO reconciles, KPI November OK (GA 154,859 vs 155,864 = SUSANTO name shared, 0.64%), SP 16/16, period history 96/96, DSE catalogue, entity, popups 0 missing, render_check OK.
- Warnings (not failures): SP Injection de-dup share 36.8% (44,410 of 120,663 pcs; booster ids recorded in MOBII and MOBO, kept once, counted as performance; fails only above 60%); UAR above 100% for 1 DSE (107.1%, hierarchy of 3 Nov).

## Watch
- November close: the month is not frozen until the December files arrive; run `daily_update.py` as soon as `DAILY_DATA_MOBII_202612` / `MOBO_202612` appear (it archives November), and check the roll with `scripts/audit_period_history.py`.
- GA D30 and the November GA close need the next GA file.
- 30 Nov productive rate (53.6%) is the month low: worth a look per branch before the incentive close.
- `CLAUDE.md` and `build_dse_kpi_feed.py` still hold the uncommitted OSA saldo change of another session; the KPI feed rebuilt here uses it.
