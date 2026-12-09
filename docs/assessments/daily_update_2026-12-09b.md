# Daily update 9 Dec 2026 (second run, 15:38)

## Arrived in raw/ since the morning run
- Only GA: `rguga_daily_outlet_inner_202612.csv`, `rguga_daily_favloc_inner_202612.csv`, `rguga_favloc_rguga_outlet_Inner_Jakarta_202612.xlsb` (written 08:31-08:32). No new MOBII, MOBO, SALMO, PJP or ENDBAL file.

## Periods
- **MTD Des vs LMTD Nov**: only the GA site / location basis moves. Sell-In, Demand, PJP and End Balance feeds are identical to the morning publication (only the build time stamps differ).
- **FM Nov vs FM Okt** and **FM Okt vs FM Sep**: untouched.

## GA
- Tagging (outlet sell-in): D1-D7 identical, 161,451 (IM3 98,686, 3ID 62,765). D8 holds 7,090 GA (IM3 0), 31% of the daily average (23,064), so the builder holds it back; cut stays **D7**.
- Fav Locs (site / location): D1-D7 revised up from 163,652 to **177,851 (+14,199)**; late IM3 rows landed on D1-D7 (D4 18,501 to 19,447, D5 17,336 to 20,617, D6 14,799 to 19,745, D7 9,266 to 14,210). D8 (16,936) held back to keep both bases at D7. GA inside Inner Jakarta 177,844; 5,242 sites, 120 kecamatan. The site-basis GA and Target Kecamatan figures differ from this morning for that reason; it is a source revision, not a builder change.
- Bulk (>= 150 GA per outlet-day), tagging D1-D7: 121,972 (76%), unchanged.

## Audits
- Pass: SP 16/16, GA 3,467/3,467, KRO, consistency 275/275, scorecard 161/161, popups, KPI November, entity, DSE catalogue, period history, `render_check` live and `PER=fmnov`.
- No code change.

## Watch
- GA D8 should complete in the next upload (tagging IM3 was still empty).
- Fav Locs days can still be revised upward while IM3 rows arrive late.
