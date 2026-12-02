# Daily update 3 Dec 2026: roll to December

## Arrived in raw/ (3 Dec 05:59-06:06)
- `DAILY_DATA_MOBII_202612.xlsb` (3 Dec 06:06), `DAILY_DATA_MOBO_202612.xlsb` and `MOBO_SALMO_202612` (2 Dec 22:53); PJP visits 1 and 2 Dec; ENDBAL snapshot 2 Dec. All cut D2.
- Month roll done by `daily_update.py`: Sell-In, Demand, PJP and ENDBAL are December (MTD Des D2 vs LMTD Nov 1-2). The November close was already frozen on 2 Dec (`data/archive/2026-11`).
- **No December GA file** (`rguga_*_202612`): GA is a placeholder (n/a, never 0).
- GA November files were rewritten 2 Dec 23:02-23:03 (see Open).

## Results (D2)
- Sell-In MTD (outlet-bound): SP Rp 311.9 jt (LMTD 1-2 Rp 19.6 jt), Voucher fisik Rp 1,027.2 jt (Rp 124.7 jt), Voucher bulk Rp 111.7 jt (Rp 59.7 jt), SALMO Rp 2,242.1 jt (Rp 1,237.4 jt). LMTD Nov 1-2 is the 1 Nov "n/a" gap period of PJP, so growth vs LMTD is read with care.
- PJP: planned 12,359, executed 11,908, productive 8,929 (entity-day basis, KPI feed). ENDBAL snapshot 2 Dec: 212,317 rows, 28,928 outlets (28,921 master, 7 non-PJP), stock Rp 8.31 B.

## Period menu (three pairs)
- FM Okt vs FM Sep (`per=oct`) and FM Nov vs FM Okt (`per=fmnov`): frozen, render check passes for `fmnov`; `per=oct` still has the 31 "program-daily has no day columns" failures that exist at HEAD before this work (not caused by the roll; open).
- MTD Des vs LMTD Nov (live): card 3 is active ("Tersedia · feed live sampai 2 Dec"). Gross Add on the card reads "n/a · GA Des belum ada (terakhir 29 Nov)" with a warning; Daily GA Trend and Gross Add keep the last GA month (November MTD vs October) until the December file arrives.
- `render_check.js`: the "sim-nov" test overwrote November; it now simulates the month after the latest real month (`sim-next`), so it follows every roll.

## December target, KPI and scheme (owner, 3 Dec 2026: use November for now)
- Target Setting: the existing carry-forward (`moClocks`) already shows "Target Desember = distribusi Target November", pro-rata 31 days.
- KPI Nov (`build_kpi_nov_feed.py`): month = December (`month`, `policy_month` 2026-11, `policy_carry`); **GA of another month is no longer mixed in**: while the GA file is November, DSE GA, MC GA and booster GA are n/a (`ga_available: false`), instead of November GA against the December pro-rata target. The page note says so ("Desember memakai kebijakan, target dan skema November sementara"). `audit_kpi_nov.js` checks that no GA of another month is in the feed.
- Program target (`mb_program` > Target): the tab shows "Desember memakai target program November sementara" (allocation ALOKASI PROGRAM NOVEMBER, pro-rata days of the running month). KRO, stock and program feeds rebuilt on December sell-in with the existing GA-behind rule.

## Audits
- Pass: SP 16/16, GA 3,467/3,467 (feed unchanged), KRO reconciles, consistency 275/275, scorecard 160/160, popups 0 missing, KPI Nov OK, entity, DSE catalogue, period history 120/120, render_check live and `PER=fmnov` OK.
- Warning: UAR above 100% for 1 DSE (107.1%, hierarchy 3 Nov).

## Open
1. **GA November basis**: `rguga_daily_outlet_inner_202611.csv` (2 Dec 23:02) has 183,924 rows, only source `RET_TAG`; the source `GA_3ID_DETAIL` (about 153,500 rows) is missing, while the xlsb of 2 Dec 23:03 holds both (about 331,000 VALID_ID rows to D30). The GA feeds were NOT rebuilt (still D29 on the previous basis, 322,180); the owner chose to wait for a corrected CSV. When it arrives: run the GA chain, then re-freeze the November close (`archive_month_close.py 2026-11 --force`, `stage_period_archive.py 2026-11`) so FM Nov carries GA D30.
2. December GA files; December targets, KPI policy and program allocation (now November carried forward).
3. `PER=oct` render failures (program-daily), pre-existing.
4. `CLAUDE.md` and `build_dse_kpi_feed.py` still hold the other session's uncommitted OSA saldo change; excluded from the commit.
