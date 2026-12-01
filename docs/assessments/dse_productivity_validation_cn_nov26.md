# DSE Productivity validation: Central North Jakarta vs the OSA workbook (27 Nov 2026)

Reference: `Data OSA Sample JAKARTA CENTRAL NORTH.xlsx` (sheets OSA SUMMARY, SELL IN SUMMARY, RGUGA SUMMARY, KPI DSE; Mobo to 26 Nov, S100 to 24 Nov, mapping note 8 Nov).
App: `website/data/dse_kpi_feed.js` (cut 26 Nov), 37 DSE of branch CENTRAL NORTH JAKARTA. Nothing in the app was changed.

## 1. What matches

| Item | Workbook | App |
|---|---|---|
| OSA target (IOH) | Rp 6,679,516,271 | Rp 6,679,516,270 (per DSE identical, 28 of 28 compared) |
| Sell-In SP target | 22,496 pcs | 22,496 pcs |
| Saldo sell-in by the DSE ("SALMO DSE") | Rp 1,657.6 M | Rp 1,660.6 M (0.2% apart) |
| Voucher Rp | Rp 701.8 M | Rp 702.7 M |
| Effective Call, average of 37 DSE | 80.5% | 81.3% (card) |
| Compliance formula | 50% UAR 5 pcs + 50% EC; index 1 / 0.97 / 0.95 / 0 at 100 / 90 / 80% | same rule |

## 2. What does not match

### OSA actual: Rp 5.55 B (workbook, 83.1%) vs Rp 2.41 B (app, 36.1%)
Workbook OSA = **SALMO INCL. ADMIN dan ANNA** + SP Rp + Voucher Rp. The app uses only the saldo the DSE transferred (MOBII), which equals the workbook column "SALMO DSE". The missing Rp 2.77 B is saldo bought by the outlets from admin / Anna.
The app already holds that measure: `demand_feed.js` Saldo Mobo (`c.SAL`, MOBO_SALMO). Per DSE it reproduces the workbook column almost exactly (Riyanto 199.04 vs 198.81 M, Dede 153.34 vs 153.46, Umar 168.1 vs 170.2, Cempaka Putih MC 1,054 vs 1,223 M; total 4.33 B vs 4.59 B). Replacing the saldo component gives about Rp 5.16 B instead of 2.47 B (comparable names only), within 6% of the workbook.

Open points that remain after that swap:
- SP Rp: workbook Rp 220 M vs app Rp 131 M (+68%), concentrated in MC-Tanah Abang, Pademangan and Tanjung Priok (Yandi 13.6 M vs 1.5 M, Amarudin 7.9 M vs 0.65 M). Cause not found in the files provided.
- Outlier: DSE MOH IQBAL (MC-Kelapa Gading) has outlet 104538 "Orion cell" with Rp 1.035 B Saldo Mobo in November. On the SAL basis that one outlet gives him OSA 1.05 B against a Rp 225 M target. Needs an outlier rule or owner confirmation.
- DSE mapping: the workbook is the 8 Nov mapping (JOKO WIDODO in MC-Tanjung Priok), the app is the 18 Nov hierarchy (MOH IQBAL). Nine names are spelt differently (M RIZKI / Muhammad Rizki, ...). The workbook's "Hery Apriyanto" has S100 = 2 vs 69 on the outlet basis, a mapping gap in the workbook itself.

### SP Sell-In: 8,779 pcs (workbook, 39.0%) vs 1,760 pcs (app, 7.8%)
The workbook counts "SELL IN" from the S100 data (column `sellin_3gb_sla`, by outlet / DSE, IM3 + 3ID), a file that is not in `raw/`. The app counts SP 3GB + S PLUS V2 (MOBII) + SP Injection (MOBO): currently 816 + 1,099 pcs for the 37 DSE.
In MOBII these DSE sold 11,978 SP pcs, of which 11,162 (93%) are classed SP Zero and therefore excluded. For 14 DSE of Kelapa Gading, Pademangan and Tanjung Priok the workbook shows 100-800 pcs per DSE where MOBII shows 13-260 pcs in total, so the two are different sources, not a different cut of the same one.
Decision needed: is S100 `sellin_3gb_sla` the official KPI source for SP Data Sell-In? If yes, its extract has to be added to `raw/`.

### PJP / Compliance
- Effective Call is consistent at average level (80.5% vs 81.3%) but not per DSE (Riyanto 91.3% workbook vs 65.9% by stop in the feed; Abdul Gafur 1.1% vs 78.9%: he made 19 of 501 planned visits). The workbook EC is labelled "IM3|3ID (S100)", so it is likely a unique-outlet basis; the app uses productive ÷ visited entity-day (18 Nov rule).
- UAR >= 5 pcs follows the SP source: workbook average 77% of the 30-outlet standard, app 298 outlets (about 27%). This alone moves the compliance index: workbook 16 DSE × 0, 10 × 0.95, 11 × 0.97; app 26 × 0, 9 × 0.95, 2 × 0.97.
- Workbook defect: KPI DSE columns "Visit retail" and "Retail NO visit" are copies of the IM3 and 3ID PJP outlet counts (columns F, G), so "Rasio Visit" is meaningless.
- PJP outlet counts are consistent: workbook counts ids (IM3 1,622 + 3ID 1,539), the app counts physical outlets (Hybrid once, 1,828).

## 3. Proposed fixes (not applied)
1. OSA saldo from MOBO SALMO (`SAL`) per DSE outlet, with an outlier cap or exclusion list; keep the MOBII saldo as a memo.
2. Owner to confirm the SP Data source (S100 vs MOBII); until then label the SP card "MOBII basis, S100 not loaded".
3. Re-run the same check for the other six areas once 1 and 2 are decided.

## 4. Applied (27 Nov 2026, owner "yes", Region Inner Jakarta)
`scripts/build_dse_kpi_feed.py`: the saldo of OSA is now the **Saldo Mobo (MOBO_SALMO) of the DSE's master outlets, every source** (demand feed `c.SAL[1]`, key = outlet key), capped at **Rp 150 Jt per outlet per month** (`OSA_SALDO_CAP_RP`, assumption, owner to confirm). Outlets with Saldo Mobo but no MOBII row (60) are added. `saldo_mtd` stays the MOBII transfer (memo), new field `saldo_mobo` is the uncapped Saldo Mobo; `metadata.osa_saldo` lists the 6 capped outlets (e.g. 17181252 Rp 5.63 B, NA_114021 Rp 1.92 B, 104538 Orion cell Rp 1.04 B).

| | before | after | Excel (Central North) |
|---|---|---|---|
| Central North OSA actual | Rp 2.49 B (37.3%) | Rp 5.35 B (80.1%) | Rp 5.55 B (83.1%) |
| Region Inner Jakarta | Rp 23.06 B (49.5%) | Rp 28.18 B (60.5% of Rp 46.6 B) | n/a |

Remaining gap to Excel in Central North (about 4%): DSE mapping 8 Nov vs 18 Nov, SP Rp value. SP Data Sell-In and UAR 5 pcs are unchanged (S100 source decision still open).

**Update 27 Nov 2026 (owner): no cap.** `OSA_SALDO_CAP_RP = None`. Region OSA Rp 37.14 B vs target Rp 46.62 B (79.7%); per branch table in `osa_by_branch_nov26.csv`. The 6 outlets above Rp 150 Jt stay listed in `metadata.osa_saldo.large_outlets_over_150jt`.
