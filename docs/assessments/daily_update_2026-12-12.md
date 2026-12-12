# Daily update 12 Dec 2026

## Arrived in raw/ (12 Dec 00:51-07:51)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612` (cut **D11**); PJP visits 11 Dec (IM3, 3ID); ENDBAL snapshot 11 Dec.
- **No new GA file**: tagging and Fav Locs stay at D9 (files of 11 Dec 01:05).
- No new file in `raw/Catalogue/` or `raw/Targets/`.
- The IM3 visit file of 11 Dec is three times larger (249,583 rows) because it also holds OUTER JAKARTA (90,569) and WEST JAVA (77,384) rows; the builder keeps `REGIONAL = INNER JAKARTA` only (81,627 rows vs 82,160 the day before; same case as 30 Oct).

## Periods
- **MTD Des vs LMTD Nov**: Sell-In, Demand, PJP D11 (LMTD Nov 1-11); ENDBAL 11 Dec; GA unchanged at D9. Targets, KPI policy and program allocation still November.
- **FM Nov vs FM Okt** and **FM Okt vs FM Sep**: not touched.

## Earlier days
- Sell-In D1-D10 (all 8 category x brand lines), Demand D1-D10 (all 6 categories) and PJP daily D1-D10 are identical to the 11 Dec publication.

## Results
- Sell-In MTD, Rp jt (LMTD): SALMO 9,434.7 (6,608.0), Voucher isi 6,101.7 (1,671.2), Starter Pack 1,703.4 (561.6; 166,842 pcs vs 49,917), Voucher blank 548.9 (518.8). 11 Dec: SALMO 607.8, Voucher isi 916.8, SP 53.6, blank 73.3.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 35,445.8 (23,603.0), Reload 21,183.7 (11,509.7), Voucher Injection 13,003.6 (5,264.2), CVM 5,307.4 (1,298.7), SP Injection 1,300.6 (448.9). SALMO (outside total) 90,578.8, 13,235 outlets.
- PJP 11 Dec: 7,944 planned, 7,743 executed (97.5%), 56.0% productive. MTD stops 96.2% executed, 54.5% productive, ad-hoc 9,407; entity-day 56,900 planned, 54,817 executed (96.3%), 40,168 productive; 14,630 PJP outlets visited (98.7%).
- Operators 567 (1 new login, outside the master, 12 planned stops; the 64 of 11 Dec are unchanged).

## Watch
- **11 Dec Voucher spike**: Voucher isi Rp 916.8 jt (typical 300-420) and Voucher Injection Rp 2,530 jt (typical 700-900), same pattern as 5 Dec. Top VCI outlets are non-master `SH...` ids (SH049133 Rp 668 jt, SH048928 Rp 477 jt, 17732292 Rp 340 jt, SH154178 Rp 262 jt). Bulk stays counted as performance (standing owner rule); report with and without.
- GA December still D9: bulk 73%, +17% without bulk vs November D1-D9 (unchanged from 11 Dec).
- 64 operator logins outside the master (11 Dec) still need the hierarchy update.
- December targets / KPI policy / program allocation still November.

## Audits
- Pass: SP 16/16, GA 3,467/3,467, KRO, consistency 275/275, scorecard 163/163, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- Warnings: SP Injection de-dup share 38.4%; UAR above 100% for 1 DSE (107.1%). No code change.
