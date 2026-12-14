# Daily update 15 Dec 2026

Owner instruction (15 Dec): run the refresh, then commit and publish without a confirmation step.

## Arrived in raw/ (14 Dec 23:03, 15 Dec 06:03)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612` (cut **D14**); PJP visits **14 Dec only** (IM3, 3ID); ENDBAL snapshot 14 Dec.
- **PJP exports for 12 and 13 Dec are still missing**: both days are flagged `missing_days`, shown as n/a ("Data not available"), left out of per-day averages and `business_days`; never zero.
- **No GA file**. The GA MSISDN CSVs removed from `raw/GA` on 14 Dec are still missing, so `build_ga_feed.py` and `build_ga_site_feed.py` cannot run; GA feeds untouched, still **D9**.
- No new file in `raw/Catalogue/` or `raw/Targets/`.

## Periods
- **MTD Des vs LMTD Nov**: Sell-In and Demand D14 (LMTD Nov 1-14), PJP D14 (12-13 Dec n/a), ENDBAL 14 Dec, GA D9. KRO, KPI Nov, program target, stock, non-PJP flags and period history rebuilt on the D9 GA with the new Sell-In and Demand. Targets, KPI policy, program allocation still November.
- **FM Nov vs FM Okt** and **FM Okt vs FM Sep**: not touched.

## Earlier days
- Demand D1-D13 (all 6 categories) and PJP daily D1-D11 identical to the 14 Dec publication; Sell-In SALMO and Voucher blank identical.
- Sell-In D1-D13: small late revisions of Rp 0.07-0.08 jt in Starter Pack and Voucher isi (IM3 and 3ID, opposite signs), source revision.

## Results (Sell-In, Demand and PJP D14)
- Sell-In MTD, Rp jt (LMTD): SALMO 11,019.3 (10,151.3), Voucher isi 7,934.0 (2,253.3), Starter Pack 1,971.6 (957.7; 193,597 pcs vs 85,178), Voucher blank 689.8 (682.4). 14 Dec: SALMO 761.3, Voucher isi 1,194.7, SP 136.4, blank 76.0.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 46,261.9 (31,945.6), Reload 26,781.9 (17,058.8), Voucher Injection 16,815.8 (7,888.5), CVM 7,648.9 (1,719.8), SP Injection 1,311.3 (454.2). SALMO (outside total) 116,755.0, 13,545 outlets.
- PJP 14 Dec: 8,668 planned, 8,211 executed (94.7%), 56.5% productive. MTD stops 96.1% executed, 54.6% productive, ad-hoc 9,996; entity-day 62,741 planned, 60,392 executed (96.3%), 44,466 productive; 14,664 PJP outlets visited (98.9%).
- Operators 570 (3 new logins outside the master, 7 planned stops).

## Watch
- **14 Dec Voucher spike**: Voucher isi Rp 1,194.7 jt (typical 300-420) and Voucher Injection Rp 2,345 jt (typical 700-900), the third spike after 5 and 11 Dec. Top VCI outlets 17529572 (Rp 767 jt), 554660 and SH042297 (Rp 276 jt each). Bulk stays counted as performance; report with and without.
- GA December frozen at D9 (bulk 73%, +17% without bulk vs November D1-D9): needs the CSV re-upload.
- Missing inputs: PJP 12-13 Dec, GA CSVs, ENDBAL 12-13 Dec snapshots (only the newest snapshot is used).
- 64 operator logins outside the master (11 Dec) still await the hierarchy update; December targets / KPI policy / program allocation still November.

## Audits
- Pass: SP 16/16, GA 3,467/3,467, KRO, consistency 278/278, scorecard 163/163, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Warnings: SP Injection de-dup share 42.3% (48,660 of 115,056 pcs); UAR above 100% for 1 DSE (107.1%). No code change.
