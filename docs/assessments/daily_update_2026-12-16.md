# Daily update 16 Dec 2026

Owner instruction (16 Dec): run the refresh, commit and publish.

## Starting point
- The December DSE mapping (`ca36982`, another session) was committed and published this morning (06:03-06:18, `DONE: everything verified`); this refresh builds on it.

## Arrived in raw/ (15 Dec 23:02-23:04, 16 Dec 06:03)
- `DAILY_DATA_MOBII_202612`, `DAILY_DATA_MOBO_202612`, `MOBO_SALMO_202612` (cut **D15**); PJP visits 11-15 Dec (IM3, 3ID), **including the previously missing 12 and 13 Dec**; ENDBAL snapshot 15 Dec.
- **No GA file**: the MSISDN CSVs are still missing from `raw/GA`; GA stays **D9** (attributes follow the December mapping via `reattribute_ga_feed.py`, quantities unchanged).

## Periods
- **MTD Des vs LMTD Nov**: Sell-In, Demand, PJP D15 (LMTD Nov 1-15), ENDBAL 15 Dec, GA D9. Targets, KPI policy, program allocation still November.
- **FM Nov vs FM Okt** and **FM Okt vs FM Sep**: not touched.

## Earlier days (vs ca36982)
- Demand D1-D14 (all 6 categories) and PJP daily figures D1-D11, D14 identical. 12 and 13 Dec move from n/a to real values.
- Sell-In D1-D14: late revisions of at most Rp 0.3 jt in Voucher isi and SALMO (IM3 and 3ID, opposite signs); SP and Voucher blank identical.

## Results
- Sell-In MTD, Rp jt (LMTD): SALMO 11,692.8 (10,152.6), Voucher isi 8,431.6 (2,261.0), Starter Pack 2,162.3 (957.7; 212,539 pcs vs 85,178), Voucher blank 778.0 (682.4). 15 Dec: SALMO 644.2, Voucher isi 482.8, SP 187.3, blank 86.2.
- Demand MOBO MTD, Rp jt (LMTD): Paket Data 49,094.3 (35,078.1), Reload 28,256.3 (18,276.1), Voucher Injection 18,364.4 (8,125.4), CVM 8,568.6 (1,859.6), SP Injection 1,319.7 (455.2). SALMO (outside total) 127,027.9, 13,524 outlets.
- PJP 12 Dec: 8,153 planned, 7,960 executed (97.6%), 57.4% productive; 13 Dec (Sunday): 15 planned, 0 executed; 14 Dec: 9,020 / 8,536 (94.6%), 56.3%; 15 Dec: 8,342 / 7,857 (94.2%), 55.3%. MTD stops 96.1% executed, 55.2% productive, ad-hoc 11,356; entity-day 71,670 planned, 69,019 executed (96.3%), 52,974 productive; 14,501 PJP outlets visited (96.9%).

## Fixes found by the audits
- `scripts/build_kro_feed.py`: a Hybrid outlet outside the GA rows whose supply row (3ID) was added first lost the demand row of the other brand (8 outlets new with the December mapping; `audit_kro` 4 checks failed, SP 5 pcs, Voucher sell-out Rp 0.5 jt, Saldo sell-out Rp 3.4 jt MTD). The second brand's id is now kept on the same row.
- `scripts/render_check.js`: the SP target total expected in `PER=fmnov` had been overwritten with the December value; the frozen November close stays 145,048, live December 144,071.

## Watch
- **December SP target total is 144,071 pcs, November was 145,048** (-977, 271 DSE target rows instead of 272, after the December mapping). The target of a departed DSE appears not to be fully inherited: to be confirmed with the mapping owner.
- GA CSVs still to be re-uploaded (D10-D15).
- Not part of this commit: uncommitted files of the DSE mapping session (`CLAUDE.md`, its assessment, `dse_*_dec2026.csv`).

## Audits
- Pass: SP, GA, KRO, consistency, scorecard, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.

## Addendum: GA to D13 (owner: "Check GA juga")
- **Correction:** the statement above that no GA file arrived is wrong. `rguga_daily_outlet_inner_202612.csv` and `rguga_daily_favloc_inner_202612.csv` were in `raw/GA` since 06:14 (content dated 15 Dec 23:05-23:11, days D1-D14) and were missed by the morning scan.
- `rguga_daily_outlet_inner_202611.csv` (the month before) is still not in `raw/GA`; only the partial national export (D1-D5 of 6 Nov) is there. `build_ga_feed_month.py` now takes the month before from the frozen November close (`data/archive/2026-11/ga_feed.json.gz`, built from that file) with ids re-mapped to the current master; November = 339,117 GA, equal to the close.
- D14 (7,602 GA, 40% of the average day) is held back as incomplete by the builder rule: **cut D13**. D1-D9 are identical to the publication for both months.

| GA (outlet tagging), D1-13 | MTD Des | LMTD Nov | Growth | FM Nov |
|---|---|---|---|---|
| IM3 | 153,938 | 69,633 | +121.1% | 183,924 |
| 3ID | 93,186 | 40,425 | +130.5% | 155,193 |
| IOH | 247,124 | 110,058 | +124.5% | 339,117 |
| IOH without bulk (>= 150 per outlet-brand-day) | 83,062 | 69,278 | +19.9% | n/a |

- Bulk is 164,062 of the 247,124 December GA (66%); November 40,780 of 110,058 (37%). Bulk stays counted (owner rule), shown with and without.
- Site basis (Fav Locs): 2026-12-01..13, 307,416 GA at Inner Jakarta sites.
- Audits and `render_check` (live and `PER=fmnov`) pass.
