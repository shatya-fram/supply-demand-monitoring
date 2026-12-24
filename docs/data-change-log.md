# Data change log

One entry per data refresh: what arrived in `raw/`, what changed in the feeds, what to watch. Newest first. Method details live in `docs/assessments/`; run the refresh with `python3 scripts/daily_update.py`.

## 1 Des 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 30 Nov (penutup November); GA tetap D29
- MOBII, MOBO, SALMO (cut D30), visit PJP 30 Nov dan snapshot ENDBAL 30 Nov (211.338 baris, 28.928 outlet). Belum ada file Desember, jadi belum ada roll bulan dan November belum dibekukan. Tidak ada file GA, Catalogue atau Targets baru; rantai GA, KRO, Stock, target program, KPI November, flag non-PJP dan period history dibangun ulang. Semua audit lulus (peringatan: de-dup SP 36,8%, UAR 107,1% untuk 1 DSE). Detail: `docs/assessments/daily_update_2026-12-01.md`.

## 30 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 29 Nov; GA tetap D24
- MOBII, MOBO, SALMO (cut D29), visit PJP 27-29 Nov dan snapshot ENDBAL 29 Nov (211.278 baris, 28.928 outlet). Tidak ada file GA, Catalogue atau Targets baru; rantai GA, KRO, Stock, target program, KPI November, flag non-PJP dan period history dibangun ulang. Semua audit lulus (peringatan: de-dup SP 37,0%, UAR 107,1% untuk 1 DSE). Detail: `docs/assessments/daily_update_2026-11-30.md`. Siang: file GA baru (30 Nov 04:44, D1-D29) dibaca, feed GA, GA site, KRO, Stock, KPI November dan period history dibangun ulang; GA dipotong di D29. Perbaikan `build_kpi_nov_feed.py`: GA DSE tanpa person id (RAJA MANGKU ALAM YANDO PASONI, 592 GA) kini ikut diatribusikan.

## 28 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 27 Nov; GA tetap D24
- MOBII, MOBO, SALMO dan visit PJP 27 Nov (cut D27), snapshot ENDBAL 27 Nov (211.201 baris, 28.928 outlet). Tidak ada file GA, Catalogue atau Targets baru; rantai GA, KRO, Stock, target program, KPI November, flag non-PJP dan period history dibangun ulang. Semua audit lulus (peringatan: de-dup SP naik ke 35,9%, UAR 107,1% untuk 1 DSE). Detail: `docs/assessments/daily_update_2026-11-28.md`.

## 27 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 26 Nov; GA tetap D24
- MOBII, MOBO, SALMO dan visit PJP 26 Nov (cut D26), snapshot ENDBAL 26 Nov (211.072 baris, 28.928 outlet). Tidak ada file GA, Catalogue atau Targets baru; rantai GA, KRO, Stock, target program, KPI November, flag non-PJP dan period history dibangun ulang. Semua audit lulus (peringatan: de-dup SP 27,0%, UAR 107,1% untuk 1 DSE). Detail: `docs/assessments/daily_update_2026-11-27.md`.

## 26 Nov 2026 (siang) · Refresh GA D24 (Fav Locs direvisi)
- GA by Outlet dan Fav Locs baru (26 Nov 07:13, D1-D25 di file; feed dipotong di D24 karena D25 parsial). Fav Locs D24 direvisi naik 10.282 -> 14.403 (1,30x tagging); tagging D1-D24 tidak berubah. KRO, Stock, program target, KPI November, flag non-PJP dan period history dibangun ulang. Detail: `docs/assessments/daily_update_2026-11-26_ga.md`.

## 26 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 25 Nov; GA sampai D24
- MOBII/MOBO/SALMO 25 Nov 23:09, PJP D25, ENDBAL snapshot 25 Nov (28.928 outlet), GA by Outlet dan Fav Locs 25 Nov 22:43 (D1-D24; Fav Locs D24 parsial 0,92x). Tidak ada file Catalogue atau Targets baru. Rantai GA, KRO, Stock, program target, KPI November, flag non-PJP dan period history dijalankan manual.
- Penjualan MTD: SP Rp 1.328,6 jt, SALMO Rp 18.150,1 jt; Demand SALMO Rp 146,39 B; PJP 179.897 planned, 172.993 actual (96,2%). Semua audit lulus (peringatan de-dup SP 27,1%). Detail: `docs/assessments/daily_update_2026-11-26.md`.

## 25 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 24 Nov; GA sampai D22 (D23 parsial)
- MOBII/MOBO/SALMO 24 Nov 23:03, PJP D24, ENDBAL snapshot 24 Nov (28.928 outlet), GA by Outlet dan Fav Locs 24 Nov 23:06 (D23 parsial: tagging 2.610, feed dipotong di D22). Tidak ada file Catalogue baru. Rantai GA, KRO, Stock, program target, KPI November, flag non-PJP dan period history dijalankan manual.
- Penjualan MTD: SP Rp 1.279,9 jt, SALMO Rp 17.279,2 jt; Demand SALMO Rp 138,67 B; PJP 171.235 planned, 164.568 actual (96,1%). LMTD SP Okt (1-24) Rp 2.545,3 jt (kemarin 1.399,9 jt) karena master hierarki 18 Nov kini dipakai (outlet bulk SH254705 masuk). Semua audit lulus (peringatan de-dup SP 27,3%). Detail: `docs/assessments/daily_update_2026-11-25.md`.

## 24 Nov 2026 (siang) · Master Hierarchy 18 Nov diterapkan: DSE, MC, semesta outlet dan flag program
- `Master_Hierarchy_20261118.xlsb` jadi sumber DSE per outlet, MC dan semesta outlet (outlet master 27.350 -> 29.175; outlet ber-DSE 14.867 -> 14.829; DSE berubah 1.056, DSE hilang 969, MC pindah 126). Kategori menambah flag program: KRO +8, DSF +71, Wholesaler hierarki 44 (sumber sendiri, TOP PLAYER tetap 24 peserta). Baseline Oktober sell-in di view A naik karena outlet bulk 3ID SH254705 (52.332 pcs SP) kini masuk master. Detail dan keputusan: `docs/assessments/master_hierarchy_18nov_assessment.md`.

## 24 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 23 Nov; GA sampai D22 (Fav Locs belum diperbarui)
- MOBII/MOBO/SALMO 23 Nov 22:44 (MOBII kembali sejalan, D23), PJP D23, ENDBAL snapshot 23 Nov (27.208 outlet), GA by Outlet 23 Nov 22:48 (D1-D22, tagging MTD 213.630). File Fav Locs tidak berubah (D22 parsial 0,98x). Rantai GA, KRO, Stock, KPI November, flag non-PJP dan period history dijalankan manual.
- Penjualan MTD: SP Rp 1.183,5 jt, SALMO Rp 16.532,2 jt; Demand SALMO Rp 132,24 B; PJP 162.840 planned, 156.297 actual (96,0%). SP Injection MTD naik ke 80.872 pcs (+22.905 pada 22-23 Nov). Semua audit lulus kecuali audit_sp (27,5% > 15%, booster). Detail: `docs/assessments/daily_update_2026-11-24.md`.

## 23 Nov 2026 · Demand dan PJP sampai 22 Nov, ENDBAL snapshot 22 Nov, GA sampai D21; Sell-In (MOBII) masih D20
- MOBO/SALMO 23 Nov 00:59 (D22), PJP D21 dan D22 (Minggu, hampir kosong), ENDBAL snapshot 22 Nov (27.206 outlet), GA by Outlet dan Fav Locs 23 Nov 00:59 (D22 parsial, feed dipotong di D21). File MOBII belum diperbarui (masih D20, 20 Nov 22:31). Rantai GA, KRO, Stock, KPI November, flag non-PJP dan period history dijalankan manual.
- Demand SALMO Rp 123,22 B; PJP 153.853 planned, 147.607 actual (95,9%); Sell-In SP Rp 1.117,6 jt dan SALMO Rp 15.571,8 jt (D20, tidak berubah). Semua audit lulus kecuali audit_sp (booster). Detail: `docs/assessments/daily_update_2026-11-23.md`.

## 21 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 20 Nov; GA sampai D19
- MOBII/MOBO/SALMO 20 Nov 22:31, PJP D20, ENDBAL snapshot 20 Nov (27.206 outlet), GA by Outlet dan Fav Locs 20 Nov 22:33 (D1-D19; tagging MTD 180.001, Fav Locs 208.127). Rantai GA, KRO, Stock, KPI November, flag non-PJP dan period history dijalankan manual (daily_update tidak membangun GA sendiri).
- Penjualan MTD: SP Rp 1.117,6 jt, SALMO Rp 15.571,8 jt; Demand SALMO Rp 111,95 B; PJP 144.978 planned, 139.018 actual (95,9%). Semua audit lulus kecuali audit_sp (booster). Detail: `docs/assessments/daily_update_2026-11-21.md`.

## 20 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 19 Nov; GA tetap D18
- MOBII/SALMO 19 Nov 23:03, PJP D19, ENDBAL snapshot 19 Nov (27.205 outlet). MOBO (3) 20 Nov 06:56 (D19, hasil scan ulang). Tidak ada file GA baru; KRO, Stock, KPI November, flag non-PJP dan period history dibangun ulang.
- Penjualan MTD: SP Rp 1.050,2 jt, SALMO Rp 14.898,4 jt; PJP 136.255 planned, 130.494 actual (95,8%). Feed KPI November kemarin masih GA D17 (langkahnya hanya jalan bila ada file GA baru), kini dibangun ulang. Detail: `docs/assessments/daily_update_2026-11-20.md`.

## 19 Nov 2026 (malam) · Refresh GA D18
- GA by Outlet dan Fav Locs baru (19 Nov 13:00, D1-D18); tagging MTD 169.326, Fav Locs 193.711 baris. D18 tagging 18.567, dengan 15 id outlet-brand >= 150 GA menyumbang 11.566 (bulk, tetap dihitung sebagai performa). Fav Locs D18 0,83x tagging (belum lengkap). KRO, Stock, flag non-PJP dan period history dibangun ulang.
- Semua audit lulus kecuali audit_sp (de-dup 39%, booster). Detail: `docs/assessments/daily_update_2026-11-19_ga.md`.

## 19 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 18 Nov; GA tetap D17
- MOBII/MOBO/SALMO 18 Nov 23:11, PJP D18, ENDBAL snapshot 18 Nov (27.204 outlet). Tidak ada file GA baru; KRO, Stock, flag non-PJP dan period history dibangun ulang.
- Penjualan MTD: SP Rp 1.020,1 jt, SALMO Rp 14.267,1 jt; Demand SALMO Rp 97,96 B; PJP 127.778 planned, 122.226 actual (95,7%). Semua audit lulus kecuali audit_sp (de-dup 39%, booster, tidak bertambah). Detail: `docs/assessments/daily_update_2026-11-19.md`.

## 18 Nov 2026 (siang) · Refresh GA D17
- GA by Outlet dan Fav Locs baru (18 Nov 05:50, D1-D17); tagging MTD 150.759, Fav Locs 176.796 baris. D1-D15 tidak berubah; D16 direvisi naik (Fav Locs 7.690 -> 8.983); D17 masih parsial (Fav Locs 1,03x tagging). KRO, Stock, flag non-PJP dan period history dibangun ulang.
- Semua audit lulus kecuali audit_sp (de-dup 39%, booster). Detail: `docs/assessments/daily_update_2026-11-18_ga.md`.

## 18 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 17 Nov; GA tetap D16
- MOBII/MOBO/SALMO 17 Nov 23:47, PJP D17, ENDBAL snapshot 17 Nov (27.204 outlet). Tidak ada file GA baru; KRO, Stock, flag non-PJP dan period history dibangun ulang.
- Penjualan MTD: SP Rp 996,0 jt, SALMO Rp 13.642,2 jt; Demand SALMO Rp 92,81 B; PJP 119.339 planned, 113.931 actual (95,5%). Semua audit lulus kecuali audit_sp (de-dup 39%, booster, tidak bertambah). Detail: `docs/assessments/daily_update_2026-11-18.md`.

## 17 Nov 2026 (siang) · Refresh GA D16
- GA by Outlet dan Fav Locs baru (17 Nov 05:57, D1-D16); tagging MTD 138.901 (IM3 82.699, 3ID 56.202), Fav Locs 162.960. D1-D15 tidak berubah; D16 masih parsial (Fav Locs 1,07x tagging). KRO, Stock, flag non-PJP dan period history dibangun ulang.
- Semua audit lulus kecuali audit_sp (de-dup 39%, booster). Detail: `docs/assessments/daily_update_2026-11-17_ga.md`.

## 17 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 16 Nov; GA tetap D15
- MOBII/SALMO 16 Nov, MOBO (2) 17 Nov, PJP D16 (file IM3 15 Nov kini ada), ENDBAL snapshot 16 Nov (27.203 outlet). Tidak ada file GA baru; KRO, Stock, flag non-PJP dan period history dibangun ulang.
- Penjualan MTD: SP Rp 963,1 jt, SALMO Rp 12.522,2 jt; Demand SALMO Rp 83,36 B; PJP 110.887 planned, 105.603 actual (95,2%). Stok ENDBAL Rp 4,13 B. Semua audit lulus kecuali audit_sp (de-dup 39% > 15%, booster). Detail: `docs/assessments/daily_update_2026-11-17.md`.

## 16 Nov 2026 (sore) · Sell-In, Demand, PJP dan ENDBAL sampai 15 Nov; GA D15
- MOBII, MOBO, SALMO 16 Nov 07:09 (D15), PJP D14 dan D15 (file IM3 15 Nov tidak ada; hari Minggu, hanya 15 kunjungan 3ID), ENDBAL snapshot 15 Nov (27.201 outlet). GA tidak berubah (D15). Semua feed kini D15. KRO, Stock, flag non-PJP dan period history dibangun manual.
- Penjualan MTD: SP Rp 926,9 jt, SALMO Rp 11.729,3 jt; Demand SALMO Rp 72,15 B; PJP 102.098 planned, 97.071 actual (95,1%). Stok ENDBAL Rp 3,74 B (Minggu). Semua audit lulus kecuali audit_sp (de-dup SP Injection 39% > 15%; D14 +9.182 pcs SP HAPPY S PLUS V2 di 8 id, tetap dihitung sebagai performa). Detail: `docs/assessments/daily_update_2026-11-16.md`.

## 16 Nov 2026 · Refresh GA D15
- GA by Outlet dan Fav Locs baru (16 Nov 05:47, D1-D15); GA tagging MTD 131.738 (IM3 78.650, 3ID 53.088), Fav Locs 153.971 baris. Fav Locs D13 direvisi naik 11.203 -> 12.651; D14 (1,13x tagging) dan D15 (1,04x) mungkin belum lengkap. Tagging D1-D13 direvisi sangat kecil (max -26 pcs). Sell-In, Demand, PJP, ENDBAL tidak berubah (file 14 Nov, D13; D14 dan D15 belum ada).
- Semua audit lulus kecuali audit_sp (de-dup SP Injection, tidak berubah). Detail: `docs/assessments/daily_update_2026-11-16_ga.md`.

## 15 Nov 2026 · Refresh GA D13
- GA by Outlet dan Fav Locs baru (15 Nov 00:42, D1-D13); GA tagging MTD 110.187 (IM3 69.633, 3ID 40.554), Fav Locs 128.512 baris. Fav Locs D9 dan D10 yang sebelumnya rendah sudah lengkap; D13 Fav Locs 1,08x tagging (pola 1,17-1,23x), mungkin belum lengkap. Sell-In, Demand, PJP, ENDBAL tidak berubah (D13).
- File bulan sebelumnya `rguga_daily_outlet_202610.csv` hilang dari `raw/GA*` dan dipulihkan dari folder OneDrive KPI (FM Oktober 287.269 cocok). Semua audit lulus kecuali audit_sp (de-dup SP Injection, tidak berubah). Detail: `docs/assessments/daily_update_2026-11-15_ga.md`.

## 14 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 13 Nov; GA tetap D10
- MOBII, MOBO, SALMO 14 Nov 06:13, PJP D13, ENDBAL snapshot 13 Nov (27.197 outlet). GA by Outlet dan Fav Locs tidak berubah (file 11 Nov, cut D10; D11-D13 belum ada). KRO, Stock, flag non-PJP dan period history dibangun manual.
- Penjualan MTD: SP Rp 692,8 jt, SALMO Rp 10.929,3 jt; Demand SALMO Rp 61,51 B; PJP 93.184 planned, 88.330 actual (94,8%), productive 49.321 (aturan Effective Call baru, aturan lama 49.372). ENDBAL: baris naik ke 189.379 karena ~57 ribu baris kosong bersaldo 0 (saldo tidak terpengaruh). Semua audit lulus kecuali audit_sp (de-dup SP Injection 27,5% > batas 15%; D13 +4.508 pcs di 3 id, tetap dihitung sebagai performa). Detail: `docs/assessments/daily_update_2026-11-14.md`.

## 13 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 12 Nov; GA tetap D10
- MOBII dan SALMO 12 Nov 23:05, PJP D12 (12 Nov 23:06), ENDBAL snapshot 12 Nov (27.192 outlet). MOBO Demand D12 masuk saat scan ulang 06:12 dengan nama `DAILY_DATA_MOBO_202611 (1).xlsb` (terbaca otomatis; berkas lama sudah tidak ada). GA by Outlet dan Fav Locs tidak berubah (file 11 Nov, cut D10).
- Penjualan MTD: SP Rp 574,9 jt, SALMO Rp 9.469,4 jt; Demand SALMO Rp 54,81 B; PJP 84.636 planned, 80.050 actual (94,6%). KRO, Stock, flag non-PJP dan period history dibangun manual. Semua audit lulus kecuali audit_sp (de-dup SP Injection 19,9% > batas 15%, tidak ada de-dup baru; menunggu keputusan pemilik). Ikut di commit: Promotor 213 -> 228 dari whitelist Nov (sesi lain). Detail: `docs/assessments/daily_update_2026-11-13.md`.

## 12 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 11 Nov; GA tetap D10
- MOBII, MOBO, SALMO 11 Nov 22:51, PJP D11 (11 Nov 22:52), ENDBAL snapshot 11 Nov (27.190 outlet). GA by Outlet dan Fav Locs tidak berubah (file 11 Nov 11:31, cut D10; D11 belum ada). KRO, Stock, flag non-PJP dan period history dibangun manual karena daily_update melewati langkah GA saat tidak ada file GA baru.
- Penjualan MTD: SP Rp 532,3 jt, SALMO Rp 8.191,7 jt; Demand SALMO Rp 48,60 B; PJP 76.194 planned, 71.867 actual (94,3%). Semua audit lulus kecuali audit_sp (de-dup SP Injection 20% > batas 15%: 4 id distributor, 3.053 pcs D11, aturan de-dup bekerja; menunggu keputusan pemilik). Detail: `docs/assessments/daily_update_2026-11-12.md`.

## 11 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 10 Nov; GA tetap D9
- MOBII dan SALMO 10 Nov 22:54, PJP D10 (10 Nov 22:50), ENDBAL snapshot 10 Nov (27.188 outlet). MOBO Demand D10 (11 Nov 05:58, ditemukan di scan ulang 06:01; SALMO MTD Rp 44,78 B). GA by Outlet dan Fav Locs tidak berubah (cut D9, D10 belum ada).
- Penjualan MTD: SP Rp 487,9 jt, SALMO Rp 7.589,1 jt; PJP 67.890 planned, 63.754 actual (93,9%). Semua audit lulus. Detail: `docs/assessments/daily_update_2026-11-11.md`.

## 10 Nov 2026 (sore) · Refresh GA D9
- Hanya GA by Outlet dan Fav Locs yang baru (10 Nov 10:40, D1-D9); GA tagging dan site kini cut D9, GA MTD 66.891 (IM3 46.246, 3ID 20.645). Tagging D1-D8 tidak direvisi. Sell-In, Demand, PJP, ENDBAL tidak berubah.
- Perhatian: Fav Locs D9 (7.763) tampak belum lengkap (0,81x tagging, hari lain 1,08-1,17x). Detail: `docs/assessments/daily_update_2026-11-10_ga.md`.

## 10 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 9 Nov; GA tetap D8
- MOBII, MOBO dan SALMO 9 Nov 22:30, PJP D9 (9 Nov 22:31), ENDBAL snapshot 9 Nov (16.269 outlet). GA tidak ada file baru (cut D8). D1-D8 tidak direvisi.
- D9: SP 5.832 pcs, SP Injection 2.432, saldo Mobo Rp 5,69 B; PJP 8.965 planned, 8.633 actual (96,3%). audit_sp kini 16/16 OK. Detail: `docs/assessments/daily_update_2026-11-10.md`.

## 9 Nov 2026 (siang) · Refresh GA D8
- Hanya GA by Outlet dan Fav Locs yang baru (9 Nov 07:11, D1-D8); GA tagging dan site kini cut D8, GA MTD 57.265. Tagging D1-D7 tidak berubah; Fav Locs D1-D7 direvisi naik (50.688 -> 54.694). Sell-In, Demand, PJP, ENDBAL tidak berubah (cut 8 Nov).
- Detail: `docs/assessments/daily_update_2026-11-09_ga.md`.

## 9 Nov 2026 · Sell-In, Demand, PJP dan ENDBAL sampai 8 Nov; GA tetap D7
- MOBII, MOBO dan SALMO 8 Nov 22:39, PJP D7-D8 (8 Nov 22:40), ENDBAL snapshot 8 Nov (16.193 outlet). GA tidak ada file baru (cut D7). Hari 1-6 tidak direvisi.
- D7 ada bulk SP 21.006 pcs dan SP Injection 30.095 pcs (Babelan, Bekasi Tengah, Pasar Minggu, Cipayung); D8 Minggu PJP planned 34 actual 0. Detail: `docs/assessments/daily_update_2026-11-09.md`.

## 8 Nov 2026 · Refresh GA saja (D7)
- Atas permintaan pemilik, hanya GA by Outlet dan Fav Locs (file 8 Nov 10:15, D1-D7) yang dibangun; GA tagging dan site cut D7, GA MTD 49.052. Sell-In, Demand, PJP (cut 6 Nov) dan ENDBAL (5 Nov) menunggu file besok.
- D6 tidak direvisi (10.799), D7 12.810 juga tinggi; konfirmasi ke Victor. Detail: `docs/assessments/daily_update_2026-11-08_ga.md`.

## 7 Nov 2026 · Sell-In, Demand, PJP dan GA sampai 6 Nov
- MOBII, MOBO dan SALMO November 7 Nov 03:26, PJP 6 Nov, GA tagging dan Fav Locs D1-D6 (file 7 Nov 03:29). ENDBAL tetap snapshot 5 Nov (belum ada file 7 Nov). Cut sejajar: Sell-In, Demand, PJP, GA = 6.
- GA D6 10.799 (dua kali D5) dari 3 outlet (17452102, SH155202, 153825); audit SP: satu kejadian SH254705 3.999 pcs S PLUS V2 diperlakukan duplikat oleh aturan de-dup. Detail: `docs/assessments/daily_update_2026-11-07.md`.

## 6 Nov 2026 · Sell-In, Demand dan PJP sampai 5 Nov; GA November (D3); ENDBAL snapshot 5 Nov
- MOBII, MOBO dan SALMO November 6 Nov 00:31, PJP 5 Nov, ENDBAL snapshot 5 Nov. GA by Outlet dan Fav Locs November masuk dari file MSISDN (cut D3); bulan lalu GA Oktober dibangun dari MSISDN (287.269, sekitar 11% di bawah workbook 323.890). Vanguard status 5 Nov.
- Audit KRO sempat gagal 8 cek (sudah ada sebelum refresh); diperbaiki di `build_kro_feed.py` (commit `341d6d0`), feed KRO dibangun ulang dari feed 6 Nov. Detail: `docs/assessments/daily_update_2026-11-06.md`.

## 5 Nov 2026 · Sell-In, Demand dan PJP sampai 4 Nov; ENDBAL snapshot 4 Nov
- MOBII, MOBO dan SALMO November diperbarui 4 Nov 23:11, PJP 4 Nov, ENDBAL snapshot 4 Nov. Sell-In, Demand dan PJP sama-sama cut 4 Nov. Tidak ada file GA, Fav Locs atau Vanguard baru.
- Detail: `docs/assessments/daily_update_2026-11-05.md`.

## 4 Nov 2026 · Sell-In, Demand dan PJP sampai 3 Nov; ENDBAL snapshot 3 Nov
- Sell-In, Demand dan PJP cut 3 Nov. MOBO November sempat belum tersinkron ke `raw/`; runner kini melewati langkah Demand bila MOBO bulan berjalan belum ada agar feed tidak tertimpa data Oktober.
- Detail: `docs/assessments/daily_update_2026-11-04.md`.

## 3 Nov 2026 · file November pertama (MOBII, MOBO, SALMO, PJP 2 Nov, ENDBAL 2 Nov)
- Sell-In, Demand dan PJP berganti ke November (cut 2 Nov). PJP November berdiri sendiri; Oktober ada di arsip periode. GA tetap Oktober (belum ada file November).
- Format baru: MOBO memakai `organization_id` / `product_name`; MOBII hanya `MTD_*` (LMTD / FM dari workbook Oktober). Builder disesuaikan. Detail: `docs/assessments/daily_update_2026-11-03.md`.

## 2 Nov 2026 · PJP, MOBII, SALMO and GA by Outlet to 31 Oct (October closed); ENDBAL snapshot 1 Nov; MOBO demand to 31 Oct (re-upload 08:50)
| Scope | Source | Change |
|---|---|---|
| PJP visits | `*_visit_dse_202610__31_31.zip` (2 Nov 00:23) | Cut 30 -> **31 Oct**, 27 business days (1 Nov is a Sunday, no file). Planned 188,537 -> **197,617**, executed 151,721 -> **159,340**, hit rate 80.5 -> **80.6%**. |
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` | Cut 30 -> **31 Oct**. Full October: SP Rp 3.26 B, Voucher isi 5.75 B, Voucher blank 0.93 B, Saldo 22.13 B. |
| MOBO_SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` | Full October Rp **155.38 B**, 13,708 outlets (September Rp 143.39 B). |
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (2 Nov 08:50, re-upload) | Day 31 now complete for all categories. October total demand (RLD+VCI+CVM+PKT) Rp 115.21 -> **119.63 B** vs September Rp 106.50 B (+12.3%); the first 2 Nov file stopped at 30 Oct. |
| GA by Outlet | `Daily_RGUGA_OUTLET_202610 (1).xlsb` (2 Nov 07:28) | Cut 27 -> **31 Oct**. IM3 156,019 -> **195,556**, 3ID 92,128 -> **128,334**. |
| ENDBAL | snapshot 1 Nov (`endbal_20261101.zip`) | Snapshot 30 Oct -> **1 Nov**: 129,807 rows, 18,282 outlets; sell-in cut 31 Oct. |
| Builders / audits | `build_penjualan_feed.py`, `build_ga_feed.py`, `audit_ga.js` | LMTD days clipped to the 30 days of September (cut 31 failed the refresh); GA file accepted with a browser-copy suffix ` (1)`; GA audit handles zero remaining days and a site feed that ends before the outlet file. |
| GA per site | `rguga_daily_outlet_202610.csv` (2 Nov 09:12) | Cut 27 -> **31 Oct**, 2,684,853 MSISDN rows. GA at Inner Jakarta sites 212,541 -> **287,550**, 5,606 sites. 30-31 Oct daily GA is lower in both GA files (outlet file 18,152 and 13,009 vs about 22,000): confirm with Victor that these days are final. |
| Not updated | Fav Locs, Vanguard | Fav Locs 26 Oct, Vanguard 29 Oct. |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,629), `audit_consistency` (278), `audit_kro`, `audit_sp` (16), `audit_dse_catalogue`, `audit_entity` pass. Assessment (incl. September / October / November readiness): `docs/assessments/daily_update_2026-11-02.md`. |

## 31 Oct 2026 · PJP visits, MOBII, MOBO, SALMO and ENDBAL to 30 Oct; visits builder reads Inner Jakarta only
| Scope | Source | Change |
|---|---|---|
| PJP visits | `*_visit_dse_202610__30_30.zip` (31 Oct 00:43) | Cut 29 -> **30 Oct**, 26 business days. Planned 180,801 -> **188,537**, executed 144,772 -> **151,721**, hit rate 80.1 -> **80.5%**, coverage 99.3 -> **99.1%** (not visited MTD 100 -> 130). The 30 Oct export is Circle-wide (OUTER JAKARTA, WEST JAVA included), so `generate_dse_visits_feed.py` now keeps only `REGIONAL = INNER JAKARTA` rows (owner, 31 Oct 2026). Days 1-29 Oct lose 729 non-Inner Jakarta / test stops (-0.4%, e.g. 29 Oct 9,387 -> 9,355). A covered day with no Inner Jakarta stop (Sun 18 Oct) stays as a 0 / 0 day. |
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (31 Oct 00:42) | Cut 29 -> **30 Oct**. MTD SP Rp 2.72 B, Voucher isi 5.63 B, Voucher blank 0.89 B, Saldo 21.19 B. |
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (31 Oct 00:42) | Cut 29 -> **30 Oct**. Total demand (RLD+VCI+CVM+PKT) MTD Rp 110.81 -> **115.21 B**. |
| MOBO_SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` (31 Oct 00:42) | Saldo Mobo MTD Rp 143.10 -> **150.89 B**, 13,674 outlets, last day 30 Oct. |
| ENDBAL | snapshot 30 Oct (`endbal_20261030.zip`) | Snapshot 29 -> **30 Oct**: 129,769 rows, 18,281 outlets. |
| Not updated | GA by Outlet, GA per site, Fav Locs, Vanguard | No new file: GA stays at 27 Oct, Vanguard at 29 Oct. |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,629), `audit_consistency` (278), `audit_kro`, `audit_sp` (16), `audit_dse_catalogue`, `audit_entity` pass. Assessment: `docs/assessments/daily_update_2026-10-31.md`. |

## 30 Oct 2026 · PJP visits, MOBII, MOBO, SALMO and ENDBAL to 29 Oct; Vanguard file of 29 Oct
| Scope | Source | Change |
|---|---|---|
| PJP visits | `*_visit_dse_202610__29_29.zip` (29 Oct 22:56) | Cut 28 -> **29 Oct**, 25 business days. Planned 171,414 -> **180,801**, executed 136,014 -> **144,772**, hit rate 79.3 -> **80.1%**, coverage 99.3% (not visited MTD 110 -> 100). |
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (30 Oct 06:40) | Cut 28 -> **29 Oct**. MTD SP Rp 2.54 B, Voucher isi 5.50 B, Voucher blank 0.84 B, Saldo 19.95 B. |
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (29 Oct 22:55) | Cut 28 -> **29 Oct**. Total demand (RLD+VCI+CVM+PKT) MTD Rp 106.90 -> **110.81 B**. |
| MOBO_SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` (29 Oct 22:55) | Saldo Mobo MTD Rp 137.04 -> **143.10 B**, 13,553 outlets, last day 29 Oct. |
| ENDBAL | snapshot 29 Oct (`endbal_20261029.zip`) | Snapshot 28 -> **29 Oct**: 129,703 rows, 18,246 outlets. |
| Vanguard 5G | `Vanguard_InnerJKT_*_Step1-5_LIVE_29Okt2026.xlsx` | First file read by `build_vanguard_feed.py`; steps done 1,222 / 708 / 866 / 785 / 1,069, 491 sites complete. |
| Not updated | GA by Outlet, GA per site, Fav Locs | No new file: GA stays at 27 Oct. |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,629), `audit_consistency` (278), `audit_kro`, `audit_sp` (16), `audit_dse_catalogue`, `audit_entity` pass. Assessment: `docs/assessments/daily_update_2026-10-30.md`. |

## 29 Oct 2026 · PJP visits, MOBII, MOBO, SALMO and ENDBAL to 28 Oct; GA to 27 Oct
| Scope | Source | Change |
|---|---|---|
| PJP visits | `*_visit_dse_202610__28_28.zip` (28 Oct 22:27) | Cut 27 -> **28 Oct**, 24 business days. Planned 162,592 -> **171,414**, executed 127,741 -> **136,014**, hit rate 78.6 -> **79.3%**, coverage 99.2 -> **99.3%** (not visited MTD 123 -> 110). |
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (28 Oct 22:26) | Cut 27 -> **28 Oct**. MTD SP Rp 2.52 B, Voucher isi 5.26 B, Voucher blank 0.71 B, Saldo 17.79 B. |
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (29 Oct 05:52) | Cut 27 -> **28 Oct**. Total demand (RLD+VCI+CVM+PKT) MTD Rp 103.22 -> **106.90 B**. |
| MOBO_SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` (28 Oct 22:26) | Saldo Mobo MTD Rp 130.05 -> **137.04 B**, 13,493 outlets, last day 28 Oct. |
| ENDBAL | snapshot 28 Oct (`..._2026-10-29_05-17-58*.csv`) | Snapshot 27 -> **28 Oct**: 129,525 rows, 18,246 outlets. |
| GA by Outlet / site | `Daily_RGUGA_OUTLET_202610.xlsb`, `rguga_daily_outlet_202610.csv` (28 Oct 22:31) | Cut 26 -> **27 Oct**. GA Oct IM3 144,243 -> **156,019**, 3ID 82,669 -> **92,128**. Fav Locs: no new file. |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,629), `audit_consistency` (278), `audit_kro`, `audit_sp` (16), `audit_dse_catalogue`, `audit_entity` pass. Assessment: `docs/assessments/daily_update_2026-10-29.md`. |

## 28 Oct 2026 (midday) · MOBO, SALMO and ENDBAL to 27 Oct
| Scope | Source | Change |
|---|---|---|
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (28 Oct 02:04) | Cut 26 -> **27 Oct**. Total demand (RLD+VCI+CVM+PKT) MTD Rp 98.24 -> **103.22 B**. |
| MOBO_SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` (28 Oct 02:04) | Saldo Mobo MTD Rp 125.62 -> **130.05 B**, 13,404 outlets, last day 27 Oct. |
| ENDBAL | snapshot 27 Oct (`endbal_20261027.zip`) | Snapshot 26 -> **27 Oct**: 129,321 rows, 18,225 outlets, stock Rp 3.52 B, 5,570 zero-stock outlets. |
| Not updated | GA by Outlet, GA per site, Fav Locs | No 27 Oct file yet: GA stays at 26 Oct. |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,683), `audit_consistency` (278), `audit_kro`, `audit_sp` (16), `audit_dse_catalogue`, `audit_entity` pass. Assessment: `docs/assessments/daily_update_2026-10-28_siang.md`. |

## 28 Oct 2026 · PJP visits and MOBII to 27 Oct
| Scope | Source | Change |
|---|---|---|
| PJP visits | `*_visit_dse_202610__27_27.zip` (27 Oct 22:46) | Cut 26 -> **27 Oct**: 23 business days, no missing day. Planned 154,105 -> 162,592, executed 119,868 -> 127,741, hit rate 77.8% -> 78.6%; coverage MTD 99.1% -> **99.2%** (not visited MTD 139 -> 123; 3d 909 -> 959, 7d 309 -> 279 on working-day windows). |
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (28 Oct 05:44) | Cut 26 -> **27 Oct**. MTD Rp: SP 2.40 B, Voucher 5.07 B, Saldo 16.78 B. |
| Not updated | MOBO, SALMO, ENDBAL, GA | No 27 Oct file yet: demand, Saldo Mobo, End Balance and GA stay at 26 Oct, so cuts differ by one day. |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,683), `audit_consistency` (278), `audit_kro`, `audit_sp` (16), `audit_dse_catalogue`, `audit_entity` pass. Assessment: `docs/assessments/daily_update_2026-10-28.md`. |

## 27 Oct 2026 (night) · GA by Outlet, GA per site and Fav Locs to 26 Oct
| Scope | Source | Change |
|---|---|---|
| GA by Outlet | `Daily_RGUGA_OUTLET_202610.xlsb` (27 Oct 11:54) | GA cut 24 → **26 Oct**. GA Okt IM3 124,332 → **144,243**, 3ID 66,334 → **82,669**. KRO feed and catalogue rebuilt on the new cut. |
| GA per site | `rguga_daily_outlet_202610.csv` (27 Oct 11:49) | 1,416,785 → **1,999,094** rows (1-26 Oct); GA at IJ sites 197,774, 5,569 sites, 120 kecamatan. |
| Fav Locs | `Daily_RGUGA_favloc_202610.xlsb` (27 Oct 11:55) | Cross-check only (no builder): IJ IOH 1-26 Oct 189,665 vs site CSV 197,774 (+4.3%, was 0.45% at 20 Oct): ask the uploader. |
| Watch | | Daily GA jumps from 74k (20 Oct) to 134k (26 Oct) circle-wide, IJ 7k to 19.4k; present in the source, no duplicate MSISDN-days. Assessment: `docs/assessments/daily_update_2026-10-27_ga.md`. |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,683), KRO, DSE catalogue, entity pass. |

## 27 Oct 2026 (evening) · QA decisions applied
| Scope | Change |
|---|---|
| Territory master | De-duplicated: 3 id-less `0_0` rows and 7 duplicate rows dropped, 16,130 → 16,120 outlets (14,958 with a DSE = PJP base; "belum divisit" MTD 139, no more 169 / 170 split). Territory, sell-in, target, map and coverage feeds rebuilt. |
| PJP windows | "Not visited last 3 / 7 days" count working days (Sundays skipped): at cut 26 Oct the 3-day window is 23, 24, 26 Oct (not visited 3d 909, 7d 309). |
| End Balance | "Kemarin" cards use the last working day (26 Oct) vs the working day before (24 Oct). |
| Gross Add | GA target cards shown on the site / location basis only. |
| Checks | `render_check`, `audit_scorecard` (164), `audit_ga` (3,683), `audit_consistency` (278), `audit_kro`, `audit_dse_catalogue`, `audit_entity` pass. |

## 27 Oct 2026 (later) · MOBII to 26 Oct
| Scope | Source | Change |
|---|---|---|
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (26 Oct 22:49, arrived after the morning refresh) | Cut 25 → **26 Oct**; all feeds except GA (24 Oct) are now on 26 Oct. MTD Rp B: SP 2.27 (26 Oct Rp 153 Jt), voucher isi 4.87 (26 Oct Rp 1.71 B), voucher blank 0.57, saldo transfer 15.61 (26 Oct Rp 2.04 B), SP Injection 0.81. DSE KPI cut 26. |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,845), `audit_consistency` (278) pass. |

## 27 Oct 2026 (PJP, MOBO, SALMO and ENDBAL to 26 Oct; MOBII and GA unchanged)
| Scope | Source | Change |
|---|---|---|
| PJP visits | `*_visit_dse_202610__26_26.zip` (26 Oct 22:37) | Cut 25 → **26 Oct**: 26 days, 22 business days, no missing day. MTD coverage of PJP outlets 98.9% → **99.1%** (not visited 169 → 140), target hit 76.8% → **77.8%**, productive rate 45.7% → 45.6%. |
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (still the 25 Oct 22:28 file) | **No new file**: cut stays 25 Oct. Penjualan and DSE KPI sell-in are one day behind PJP and demand. |
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (26 Oct 22:36) | Cut 25 → **26 Oct**. Total demand (RLD+VCI+CVM+PKT) MTD Rp 93.84 → **98.24 B** (26 Oct Rp 4.38 B). |
| SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` (26 Oct 22:36) | Saldo Mobo demand Rp 119.58 → **125.62 B** (26 Oct Rp 6.04 B); file and MOBO both at 26 Oct, nothing held back. |
| ENDBAL | `endbal_20261026.zip` / report of 27 Oct 01:49 | Snapshot 25 → **26 Oct**: 129,292 rows, 18,211 outlets. |
| GA | none | Cut stays **24 Oct** (no new RGUGA file). |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,845), `audit_consistency` (278) pass. |

## 26 Oct 2026 (refresh to 25 Oct; GA to 24 Oct)
| Scope | Source | Change |
|---|---|---|
| PJP visits | `*_visit_dse_202610__23_23 / 24_24 / 25_25.zip` (25 Oct 22:29; a second copy of the same files sits in `MOBI VISIT DSE/OneDrive_1_10-26-2026 (1)/`, dropped by the md5 de-duplication) | Cut 23 → **25 Oct**: 25 days, 21 business days, no missing day. The re-issued 23 Oct file equals the one of 23 Oct (8,214 planned, 7,716 executed). 24 Oct (Sat): planned 9,092, executed 8,262, productive 4,290. **25 Oct (Sun): planned 11, executed 0** (no PJP on Sunday, same as 4, 11 and 18 Oct). MTD coverage of PJP outlets 98.5% → **98.9%** (not visited 229 → 169), target hit 75.8% → 76.8%, productive rate 45.2% → 45.7%. |
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (25 Oct 22:28) | Cut 23 → **25 Oct**. MTD Rp B: SP 1.40 → **2.11** (24 Oct Rp 575 Jt), voucher isi 2.91 → 3.16, voucher blank 0.42 → 0.48, saldo transfer 12.74 → 13.58, SP Injection 0.76. 25 Oct (Sunday) is a low day (SP Rp 139 Jt, voucher Rp 3 Jt, saldo about 0), like the earlier Sundays. |
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (25 Oct 22:28) | Cut 23 → **25 Oct**. Total demand MTD Rp 86.41 → **93.84 B** (24 Oct Rp 3.88 B, 25 Oct Rp 3.56 B); LMTD 1–25 Sep Rp 82.33 B, growth **+14.0%** (+14.9% at cut 23); Last FM Rp 106.50 B, gap −12.66 B. RLD 13.69, VCI 13.06, CVM 2.88, PKT 64.22, SP Injection 0.76 B. CVM sheet again carried RECARGE copies (55,774 rows, Rp 32.0 B removed). |
| SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` (25 Oct 22:28) | Saldo Mobo demand Rp 111.77 → **119.58 B**; LMTD 1–25 Sep Rp 110.01 B, growth **+8.7%** (+12.7% at cut 23). File and MOBO both at 25 Oct, nothing held back. |
| ENDBAL | `endbal_20261025.zip` (26 Oct 05:29; report 26 Oct 04:21); the zips of 22 and 24 Oct were extracted again (same CSVs) | Snapshot 23 → **25 Oct**: 129,161 rows, 18,211 outlets (master 16,025, adhoc 2,186). |
| GA | `Daily_RGUGA_OUTLET_202610.xlsb` (26 Oct 05:30) | Cut 21 → **24 Oct**. IOH October GA 160,384 → **190,666** pcs (IM3 105,963 → 124,332; 3ID 54,421 → 66,334); September unchanged. One day behind sell-in. |
| Derived | | DSE KPI cut 25 (visits cut 25); KRO feed rebuilt and reconciles; weekly PJP mapping unchanged (Smartbeat file of 21 Oct). |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,710), `audit_kro`, `audit_dse_catalogue`, `audit_entity` pass. |

## 24 Oct 2026 (refresh to 23 Oct)
| Scope | Source | Change |
|---|---|---|
| PJP visits | `*_visit_dse_202610__23_23.zip` (23 Oct 23:22) | Cut 22 → **23 Oct**: 23 days, 20 business days, no missing day. 23 Oct: planned 8,214, executed 7,716, productive 4,272. MTD coverage of PJP outlets 96.3% → **98.5%** (not visited 552 → 229), target hit 74.7% → 75.8%. |
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (23 Oct 23:22) | Cut 22 → **23 Oct**. MTD Rp B: SP 0.89 → **1.40** (23 Oct Rp 511 Jt, the largest SP day of the month), voucher isi 2.52 → 2.91, voucher blank 0.35 → 0.42, saldo transfer 12.03 → 12.74. |
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (re-issued 24 Oct 06:34; the first run of the day still had the 22 Oct file) | Cut 22 → **23 Oct**. Total demand MTD Rp 83.38 → **86.41 B** (23 Oct Rp 3.02 B); LMTD 1–23 Sep Rp 75.20 B, growth **+14.9%** (was +16.1% at cut 22); Last FM Rp 106.50 B, gap −20.09 B. RLD 12.44, VCI 12.50, CVM 2.63, PKT 58.84, SP Injection 0.72 B. CVM sheet again carried RECARGE copies (56,990 rows, Rp 36.0 B removed). |
| SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` (23 Oct 23:22) | Saldo Mobo demand Rp 106.25 → **111.77 B** (23 Oct Rp 5.52 B). While the MOBO file was still on 22 Oct the SALMO file (23 Oct) was ahead; the builder now **holds back SAL days after the MOBO cut** (`metadata.salmo.held_after_cut`, `file_last_day`) so MTD, LMTD and the daily table stay on one window. With the 23 Oct MOBO file nothing is held. |
| ENDBAL | `endbal_20261023.zip` (24 Oct 06:22; report 24 Oct 06:11) | Snapshot 22 → **23 Oct**: 129,107 rows, 18,182 outlets (master 16,025, adhoc 2,157). |
| GA | unchanged | Cut **21 Oct** (refreshed by another session on 23 Oct); two days behind sell-in. |
| Derived | | DSE KPI cut 23 (visits cut 23); KRO feed rebuilt and reconciles; weekly PJP mapping unchanged. |
| Checks | | `render_check`, `audit_scorecard` (164), `audit_ga` (3,707), `audit_kro`, `audit_dse_catalogue`, `audit_entity` pass. |

## 23 Oct 2026 (afternoon) · GA refresh to 21 Oct
| Scope | Source | Change |
|---|---|---|
| GA tagging | `Daily_RGUGA_OUTLET_202610.xlsb` (23 Oct 04:15, 87.0 MB; was 81.1 MB on 21 Oct) | `build_ga_feed.py`: cut 20 → **21 Oct**. GA IM3 105,963 + 3ID 54,421 = **160,384** (1 Oct–21 Oct; 21 Oct alone 7,559); 30,824 brand-outlet rows, 23,017 physical outlets. |
| GA site location | `rguga_daily_outlet_202610.csv` (23 Oct 04:16, 248.3 MB; **the uploader dropped the `Site_` prefix**, same 22 columns; 1,416,785 rows, 1–21 Oct, days 1–20 identical to the 22 Oct file) | `build_ga_site_feed.py` now takes `*rguga_daily_outlet_*.csv` (newest wins). GA in Inner Jakarta sites **140,376** (21 Oct alone 9,203); 5,523 sites, 121 kecamatan. |
| KRO | derived | `build_kro_feed.py` rebuilt on the new GA feed. |
| Not consumed | `GA by Fav Locs/Daily_RGUGA_Kecamatan_202610.xlsb`, `adhoc_rguga_daily_kec_202610.xlsb` | Unchanged since 22 Oct 12:33 / 13:38 (still 1–20 Oct); the official site-location summary is read by analysis only, no builder. |
| Checks | | `render_check`, `audit_ga` (3,914), `audit_kro`, `audit_scorecard` (164) pass. |

## 23 Oct 2026 · catalogue workbook re-saved (no substantive change)
| Scope | Source | Change |
|---|---|---|
| Governed catalogue | `raw/Catalogue/CATALAGUE_INNER_JAKARTA_202610.xlsb` (re-saved 22 Oct 19:28) | `build_catalogue_overlay_inputs.py` and `apply_final_dse_mapping.py` re-run: FINAL_20261020 (22,426 brand-outlet rows), DSE logins, pairing (7,229 pairs), outlet types, programs (AVA 297, DTU 331, KRO 587, Promotor 199, Wholesaler 117) and the outlet catalogue (16,614 rows) are **identical** to the 21 Oct run; every count of `apply_report.json` is unchanged (14,960 outlets with FINAL DSE, 421 pairs held, 306 swaps accepted). Only `outlet_locations.csv` differs: 6 outlet names (capitalisation, and three `Unnamed Outlet` now blank, taken from the current feeds) plus `generated_at`. The territory master and the downstream feeds do not change, so no re-run of the chain was needed. |

## 23 Oct 2026 (refresh to 22 Oct)
| Scope | Source | Change |
|---|---|---|
| PJP visits | `*_visit_dse_202610__22_22.zip` (22 Oct 22:30) | Cut 21 → **22 Oct**: 22 days, 19 business days, no missing day. 22 Oct: planned 8,709, executed 8,068, productive 4,641. MTD coverage of PJP outlets 93.4% → **96.3%** (not visited 992 → 552), target hit 73.3% → 74.7%. |
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (22 Oct 22:30) | Cut 21 → **22 Oct**. MTD Rp B: SP 0.73 → 0.89, voucher isi 2.03 → 2.52, voucher blank 0.30 → 0.35, saldo transfer 10.58 → 12.03, SP Injection 0.68 → 0.70. |
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (22 Oct 22:30) | Cut 21 → **22 Oct**. Total demand MTD Rp 80.38 → **83.38 B** (22 Oct Rp 3.01 B); LMTD 1–22 Sep Rp 71.83 B, growth **+16.1%**. RLD 12.28, VCI 12.20, CVM 2.50, PKT 56.40 B. CVM sheet again carried RECARGE copies (57,632 rows, Rp 36.0 B removed). |
| SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` | Saldo Mobo demand Rp 100.75 → **106.25 B** (22 Oct Rp 5.50 B); LMTD 1–22 Sep Rp 94.37 B (+12.6%); September full month 143.39 B. Non-PJP ids included (rule of 22 Oct). |
| ENDBAL | `endbal_20261022.zip` (23 Oct 05:31; report 23 Oct 04:38) | Snapshot 21 → **22 Oct**: 128,951 rows, 18,196 outlets (master 16,025, adhoc 2,171). The same zip was also dropped into `raw/MOBI VISIT DSE/` (identical copy, ignored by the visit discovery). |
| GA | `Daily_RGUGA_OUTLET_202610.xlsb` unchanged (21 Oct 16:33) | GA stays at **20 Oct**, now two days behind the other feeds. `Site_rguga_daily_outlet_202610.csv` (22 Oct 15:57) was consumed by `build_ga_site_feed.py` (Gross Add › Site location GA). |
| KPI / KRO / PJP mapping | derived | DSE KPI cut 22 (visits cut 22); KRO feed rebuilt; weekly PJP mapping unchanged (Smartbeat file of 21 Oct). |
| **Not consumed** | `MOBI TRansfer Balance/inner_tf_balance_202610____22_22.csv` (23 Oct 05:34) | **New layout**: "Transfer Balance Report", comma CSV, header `DateTime, Transaction ID, …, Organization Type, Organization ID, Credit Party ID, Account Type, Amount, …` (8,713 rows, 22 Oct only, 8,599 Completed = Rp 5.50 B; Organization Type Outlet 6,114 / Dealer 2,551 / SDP 48; 3,994 credit-party outlets). `build_sellin_feed.py` reads `MOBI TRansfer Balance/*.csv` but expects the pipe-delimited MOBI report (`TRANSACTION DATETIME` header), so this file is **skipped silently** (Sell-In feed still 1–10 Oct). It carries the Dealer / SDP → outlet saldo flows (Phase 1 item 1, distributor fill-in): owner to decide whether to build a reader; the daily dashboard saldo already comes from MOBII SALMO. |
| Not consumed (listed) | `GA by Fav Locs/Daily_RGUGA_Kecamatan_202610.xlsb`, `adhoc_rguga_daily_kec_202610.xlsb` (22 Oct), `IOH SELL IN … 21 OCT UPDATE 2026.csv` (national, incl. West Java), `MOBO TRANSACTION DETAILS/trx_details_20261022__01..03.csv`, `Catalogue/CATALAGUE_INNER_JAKARTA_202610.xlsb` re-saved 22 Oct 19:28 (catalogue overlay not re-run) | No builder reads them in the daily refresh. |
| Checks | | `render_check`, `audit_scorecard` (152), `audit_ga` (3,902), `audit_kro` pass. |

## 22 Oct 2026 (ids outside the master kept as non-PJP)
| Scope | Source | Change |
|---|---|---|
| MOBO demand, SALMO (Oct and Sep) | `build_demand_feed.py` `resolve()` | Owner decision: ids that are neither a master outlet nor in the adhoc list are **no longer dropped**; they are kept as **non-PJP outlets** (key `A:UNK:<id>`, outside the master territory, row field `um = 1`; master outlets stay PJP). 116 ids (October and September). All categories now reconcile to the file totals: Saldo Mobo October **Rp 100.75 B** (was 90.42 B attributed; Rp 10.33 B sits in 60 non-PJP ids), September LMTD (1–21) **Rp 90.35 B** (was 80.08 B) and full month **Rp 143.39 B** (was 128.97 B; Rp 14.42 B in 58 ids). RLD, VCI, CVM and SP Injection have no material unmapped value; Paket Data Rp 0.03 B. Largest SALMO ids: `D202402224` Rp 1.93 B, `SH254705` Rp 1.16 B, `D320240403` Rp 0.86 B (most ids start with `D` and look like distributor / partner accounts, not retail outlets: to be confirmed by the data owner). `metadata.unmapped` lists the count. KRO feed unchanged (6,804 rows, none of these ids). `render_check`, `audit_scorecard`, `audit_ga`, `audit_kro` pass. |

## 22 Oct 2026 (PJP visits to 21 Oct)
| Scope | Source | Change |
|---|---|---|
| PJP visits | `im3_visit_dse_202610__21_21.zip`, `3id_visit_dse_202610__21_21.zip` (21 Oct 23:42, PERIOD 21 Oct) | Cut 20 → **21 Oct**: 21 days, 18 business days, no missing day; KPI feed visits cut 21. 21 Oct: planned 8,771, executed 8,068 (92%), productive 4,829, SP 17,118 pcs, voucher 114,152, saldo Rp 584 Jt. MTD: coverage of PJP outlets 89.8% → **93.4%** (not visited 1,522 → 992), target hit 71.9% → 73.3%, productive 41.5% → 43.2%. `render_check`, `audit_scorecard`, `audit_ga`, `audit_kro` pass. |

## 22 Oct 2026 (refresh to 21 Oct)
| Scope | Source | Change |
|---|---|---|
| MOBII (Sell-In) | `DAILY_DATA_MOBII_202610.xlsb` (21 Oct 23:08) | Cut 20 → **21 Oct**. MTD Rp B: SP 0.54 → 0.73, voucher isi 1.60 → 2.03, voucher blank 0.26 → 0.30, saldo transfer 9.16 → 10.58, SP Injection 0.62 → 0.67. 21 Oct: saldo Rp 1.42 B, SP Rp 0.19 B. |
| MOBO (Demand) | `DAILY_DATA_MOBO_202610.xlsb` (21 Oct 23:08) | Cut 20 → **21 Oct**. Total demand MTD (RLD + VCI + CVM + PKT) Rp 76.45 → **80.34 B**; 21 Oct Rp 3.89 B. RLD 12.16, VCI 11.75, CVM 2.39, PKT 54.04 B. CVM sheet again carried RECARGE copies (58,229 rows, Rp 36.1 B removed; CVM stays about Rp 0.1 B per day). |
| SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` and, **new**, `DAILY_DATA_MOBO_SALMO_202609.xlsb` | October Saldo Mobo demand Rp 86.33 → **90.42 B** (to 21 Oct). The **September** file is the first one available (23,432 rows, 30 days, Rp 143.39 B; LMTD 1–21 Sep Rp 90.35 B vs October 100.75 B in the file, +11.5%): not wired into the screens yet, awaiting the owner's go-ahead. Both SALMO files had the same file time, so the builder used to pick by file time; it now takes the file of the same month as the MOBO file (`daily_update.py` passes `MOBO_SALMO_SRC`). |
| PJP visits | MOBI VISIT DSE zips | Still to **20 Oct** (no 21 Oct export yet); 20 days in the feed, no missing day. KPI feed: sell-in cut 21, visits cut 20. |
| PJP Weekly | `SMARTBEAT_WEEKLY_PJP.xlsx` (21 Oct 23:08) | New weekly beat plan, same columns as `Weekly_PJP_*_ALL_MC.xlsx`: 15,085 outlet rows (was 14,755; 13,424 keys in common, 1,661 new, 1,331 gone). Builder now reads any `*Weekly_PJP*.xlsx` (newest). Mapping: exceptions 2,805 → 2,306, outlets missing in the master 1,489 → 1,272, F12 744 → 993; 11 rows carry a compound frequency ("F4 / F12", "F8 / F4") and are flagged as exceptions (F0). |
| ENDBAL | `endbal_20261021.zip` (22 Oct 06:11, not extracted) | The zip holds the report of 22 Oct 02:48 = snapshot **21 Oct** (was 20 Oct). `daily_update.py` now extracts new CSVs from `ENDBAL*/*.zip` itself. 128,463 rows, 18,165 outlets (master 16,025, adhoc 2,140). |
| Not consumed | `SMARTBEAT_DAILY_PJP_20261022.xlsx`, `IOH SELL IN (D-2) & OUTLET LATEST TAGGING (D-1) 20 OCT UPDATE 2026.xlsb` | The daily PJP file is the **plan** for 22 Oct (7,646 routes, 552 DSE ids, 4,154 IM3 + 3,492 3ID outlets, all non-dynamic), not executed visits; no builder reads it. The IOH Sell-In / tagging workbook is a single `Sheet1`; it is not the `SELL-IN_TAG_RGUGA_OSA_OUTLET_*` target source. Both listed for the owner to decide. |
| GA | `Daily_RGUGA_OUTLET_202610.xlsb` | Unchanged (21 Oct 16:33), cut 20 Oct. |
| Checks | | `render_check`, `audit_scorecard.js` (152) and `audit_ga.js` (4,672) pass. |

## 21 Oct 2026 (GA to 20 Oct)
| Scope | Source | Change |
|---|---|---|
| GA / SSO | `GA/Daily_RGUGA_OUTLET_202610.xlsb` (21 Oct 16:33) | Cut 18 → **20 Oct**. IOH October GA 135,860 → **152,825** pcs (IM3 90,157 → 101,256; 3ID 45,703 → 51,569). Same window September unchanged (IM3 159,420; 3ID 92,775); no new anomalies (20, all September or earlier). |
| Daily refresh | MOBII / MOBO / SALMO (20 Oct 23:03), ENDBAL (21 Oct 05:14) | Feeds rebuilt in the same run: KRO feed, KPI feed and ENDBAL re-derived; `render_check`, `audit_kro.js` (reconciles) and `audit_ga.js` (4,672 checks) pass. The CVM sheet again carried RECARGE copies (58,802 rows, Rp 36.1 B removed). |

## 17 Oct 2026 (11:40 WIB)

| Scope | Source (raw/) | Cut | Change |
|---|---|---|---|
| Supply · MOBII | `Data as of 15 Oct /DAILY_DATA_MOBII_202610.xlsb` (04:35) | 15 → **16 Oct** | Day 16 added (saldo Rp 1.41 B, SP 56.8 Jt, voucher isi 89.3 Jt, blank 25.9 Jt); days 1–15 unchanged. Sell-In MTD Rp 6.51 B → **8.09 B**; MTD vs LMTD −61.4% → −55.5% (October migration low base). September full month moved again: Rp 44.13 B → 44.25 B (IM3 saldo −0.14 B, 3ID saldo +0.21 B). |
| Demand · MOBO | `DAILY_DATA_MOBO_202610.xlsb` (04:35) | 15 → **16 Oct** | Day 16 added, days 1–15 unchanged. Demand (RLD + VCI + CVM + PKT) Rp 60.95 B → **63.70 B**: Paket Data 40.50 → 42.31 B, Reload 10.21 → 10.46 B, Voucher Injection 8.47 → 9.07 B, CVM 1.77 → 1.86 B; SP Injection 0.34 → 0.36 B. **The CVM sheet of this workbook contained 61,391 rows copied from RECARGE (Rp 36.2 B); the builder drops them** (`drop_copied_rows`) so CVM stays at its real Rp 1.86 B. Without the fix total demand would have read about Rp 100 B. |
| Demand SALMO | `DAILY_DATA_MOBO_SALMO_202610.xlsb` (04:34) | 15 → **16 Oct** | Rp 67.79 B → **72.06 B** (11,865 outlets); day 16 Rp 4.27 B; days 1–15 unchanged; 55 unresolved ids = Rp 6.89 B. Still outside total demand. |
| PJP visits | `MOBI VISIT DSE/*_16_16.zip` (content 16 Oct, generated 05:28) | 01–**16 Oct**, no gap | Day 16: 7,987 planned / 6,616 executed (82.8%). Month: planned 78,135 → **86,122**, executed 51,532 → **58,148** (66.0% → 67.5%), productive 18,161 → 21,345 (36.7%), coverage 90.0% → 91.7%, never visited MTD 1,387 → 1,154, sites with 0 visits 254 → 225. Days 1–15 unchanged. |
| GA / SSO | `GA/Daily_RGUGA_OUTLET_202610.xlsb` (04:39) | 13 → **15 Oct** | Days 14–15 added (IM3 5,411 / 5,350; 3ID 3,374 / 2,978). October days 1–13 restated slightly: IM3 +60 pcs in total (largest day +40), 3ID −1. September unchanged (FM 252,195). MTD vs LMTD: IOH −1.5% → **+0.1%** (IM3 −2.0% → −1.1%, 3ID −0.6% → +2.5%); SSO MTD IM3 8,164 / 3ID 7,239. GA is one day behind the other feeds (15 vs 16 Oct). |
| ENDBAL | `ENDBAL/…2026-10-17_06-07-22*.csv` | snapshot **16 Oct** | Stock Rp 3.55 B → 3.63 B, zero-stock outlets 5,091 → 5,141. |

Notes
- `raw/Data as of 15 Oct /endbal_20261016.zip` and `raw/Data as of 15 Oct /endbal_20261016/` are copies of the ENDBAL files; only the newest snapshot date is read, so copies do no harm.
- Daily command: if the demand step fails, the other feeds continue with the previous demand feed.

## 16 Oct 2026 (second refresh, 06:00 WIB)

| Scope | Source (raw/) | Cut | Change |
|---|---|---|---|
| PJP visits | `OneDrive_2_10-16-2026 (1)/*_14_14.zip` (real 14 Oct) and `*_15_15.zip` | 01–15 Oct, no gap | 14 Oct added: 8,345 planned / 6,284 executed. Month: planned 69,790 → **78,135**, executed 45,248 → **51,532** (64.8% → 66.0%), productive 15,411 → 18,161 (35.2%), outlet coverage 87.4% → 90.0%, never visited MTD 1,739 → 1,387, sites with 0 visits 314 → 254. Days 1–13 and 15 unchanged. |
| Demand SALMO (new) | `Data as of 15 Oct /DAILY_DATA_MOBO_SALMO_202610.xlsb` | 1–15 Oct | New category `SAL` (saldo the outlet transacts to customers): Rp 67.79 B attributed to 11,622 outlets, 79% on ad-hoc ids, 50 unresolved ids = Rp 6.62 B. Shown separately, **not in total demand** (Rp 60.98 B) until its overlap with Reload / Voucher / Paket Data is confirmed. `docs/assessments/daily_data_mobo_salmo.md`. |
| MOBO demand | `DAILY_DATA_MOBO_202610 (3).xlsb` | 15 Oct | Same cell values as the 22:24 file in all five sheets: no change. |
| KPI inputs | rebuilt | visits 15 Oct | follows the new PJP days |

Notes
- The file named `*_14_14.zip` first received held 15 Oct; coverage is now read from each report's `PERIOD ->` line and byte-identical copies (a renamed `14_14` → `15_15`) are read once, otherwise IM3 15 Oct would have counted twice.
- `DAILY_DATA_MOBO_SALMO_*` is not the MOBO demand workbook; the daily command's MOBO search excludes it.
- Print sheets show "SALMO Rp x" (demand, October only) under Demand MTD and a "Demand SALMO MTD" column in the population sheet; last-FM / LMTD SALMO there stays the MOBII Sell-In.

## 16 Oct 2026 (first refresh, 05:30 WIB)

| Scope | Source | Cut | Change |
|---|---|---|---|
| Supply · MOBII | `Data as of 15 Oct /DAILY_DATA_MOBII_202610.xlsb` | 13 → **15 Oct** | Days 14–15 added (Rp 1.01 B and 1.07 B), days 1–13 unchanged. Sell-In MTD (SP + voucher + saldo) Rp 4.43 B → 6.51 B; MTD vs LMTD −68.7% → −61.4% (October migration low base). September full month +Rp 0.34 B (+0.8%) vs the previous file: small restatement, not traced per outlet. |
| Demand · MOBO | `DAILY_DATA_MOBO_202610.xlsb` | 14 → **15 Oct** | Day 15 added; days ≤ 14 unchanged. Demand (RLD + VCI + CVM + PKT) Rp 58.25 B → 60.96 B. Day 15 looks partial for Reload (48% of day 14) and SP Injection (47%); Paket Data 96%, Voucher Injection 93%, CVM 90%. |
| PJP visits | `*_14_14.zip` (content 15 Oct) | 01–15 Oct, **14 Oct n/a** | 15 Oct added: 8,282 planned / 6,646 executed. Planned 61,508 → 69,790, executed 62.8% → 64.8%. 14 Oct flagged "data not available", not zero. |
| ENDBAL | `ENDBAL/87136690_Stock Balance Daily Report_2026-10-16_*.csv` | snapshot **15 Oct** | Only the newest snapshot date is read (the 14 and 15 Oct files would have been summed): stock Rp 3.58 B → 3.55 B, zero-stock outlets 4,870 → 5,091 (master 3,013 → 3,011). |
| GA | no new file | 13 Oct | unchanged |

Tooling in the same commit: ENDBAL and GA join the daily command, stale-file warning after 36 h, PJP duplicate and period detection, DSE sum check without promotors.

## 15 Oct 2026 (evening)

| Scope | Source | Change |
|---|---|---|
| GA / SSO | `GA/Daily_RGUGA_OUTLET_202609.xlsb` re-issued 21:02 | September full month IOH 218,257 → **252,195** pcs, LMTD (1–13 Sep) 81,004 → 92,596; October MTD vs LMTD **+12.6% → −1.5%** (IM3 +4.3% → −2.0%, 3ID +34.1% → −0.6%). 3ID outlets absent from the new sheets are kept through `data/catalogues/ga_ij_outlet_registry.csv` (without them 3ID would be −5.5%). `docs/assessments/ga_rguga_outlet.md` §9. |
| Gross Add menu | — | Basis GA bar above the tabs, site NBS basis, scorecard with last full month, gap, run-rate and SSO gap, Overall Inner Jakarta table. |

## 19 Oct 2026 (refresh to 18 Oct)
| Scope | Source | Change |
|---|---|---|
| MOBII / MOBO / SALMO | files re-saved 18 Oct 22:49 | Cut 16 → **18 Oct**. Total demand MTD Rp 63.70 B → **69.03 B**; LMTD (1–18 Sep) Rp 58.75 B, growth **+17.5%**. Sell-in MTD (Rp B): SP 0.31 → 0.38, voucher isi 0.76 → 0.86, voucher blank 0.17 → 0.20, saldo transfer 6.85 → 7.62. |
| PJP visits | `*_17_17.zip`, `*_18_18.zip` (18 Oct 22:33) | 18 days in the feed, no missing day. |
| GA | `GA/Daily_RGUGA_OUTLET_202610.xlsb` (19 Oct 05:32) | Cut 15 → **17 Oct**. |
| CVM | MOBO sheet CVM | The CVM sheet again held a copy of RECARGE, now stale: equal to RECARGE up to 16 Oct and different on 17–18 Oct, so the exact-copy filter missed 13,718 rows (Rp 19.3 B + 0.7 B). Without the fix CVM read Rp 22.08 B instead of **2.08 B**. `drop_copied_rows` now also drops CVM rows whose outlet + product exist in RECARGE and agree up to day 16. 60,092 rows removed, 15,600 kept. |
| Fix | `website/app.js` | The unterminated string in the Gross Add note (KRO session) is fixed; render check passes. |

## 18 Oct 2026 (September MOBO full close)
| Scope | Source | Change |
|---|---|---|
| Demand LMTD / Last FM | `DAILY_DATA_MOBO_202609.xlsb` (18 Oct 09:44; sheets SP INJECTION, RELOAD, VOUCHER, CVM, RECHARGE; 30 days, no duplicates) | Demand feed carries per outlet and product `l[cat] = [LMTD hits, LMTD Rp, Last FM hits, Last FM Rp]`. Last FM (Rp B): Reload 12.37, Voucher Inj 22.12, CVM 6.22, Paket Data 65.75 → **106.47 B** (SP Injection 1.88 B outside total). LMTD 1–16 Sep 51.44 B vs October MTD 63.70 B (**+23.8%**; early-Oct is depressed by the migration, see CLAUDE.md). 32 unknown ids (Rp 0.04 B) are kept at region level only; 3,590 outlets had September activity only. |
| Demand reports | `website/app.js` | Scorecard, Teritori, Outlet and Product tabs and the KPI boxes show LMTD, growth, Last FM, Gap vs FM and Req RR / hari. SAL (SALMO) shows "tanpa September". |
| Daily update | `scripts/daily_update.py` | MOBO discovery is month-aware: the newest `DAILY_DATA_MOBO_YYYYMM` is the current month, the previous month is passed as `MOBO_LM_SRC`. |

## Open data items (17 Oct 2026)
1. Reload (~Rp 247 Jt) and SP Injection are low on 15 and 16 Oct against 12–14 Oct (Rp 511–864 Jt); not restated by the later file, so validate at source whether this is real.
2. Ask the MOBO owner why the CVM sheet carried RECARGE rows (the builder now removes exact copies).
3. SALMO overlap with the other MOBO categories, and the 50 unresolved ids (Rp 6.62 B), are unconfirmed; no September SALMO file for LMTD / last full month (still open on 18 Oct).
4. September full month in MOBII moves with every file (+0.34 B on 16 Oct, +0.12 B on 17 Oct); the source of the restatement is not explained.
5. GA ends 15 Oct, one day behind MOBII, MOBO and PJP (16 Oct).

## 3 Dec 2026: roll to December
| Scope | Source | Change |
|---|---|---|
| Month roll | `DAILY_DATA_MOBII/MOBO/MOBO_SALMO_202612`, PJP 1-2 Dec, ENDBAL 2 Dec | Sell-In, Demand, PJP, ENDBAL, KPI inputs rebuilt for December (cut D2, LMTD = Nov 1-2); period history has 2026-12 without GA (n/a). |
| GA | `rguga_daily_outlet_inner_202611.csv` (2 Dec 23:02) | Not used: lacks `GA_3ID_DETAIL` (183,924 vs about 331,000 in the xlsb). GA feeds unchanged (D29); waiting for a corrected CSV. |
| KPI Nov | `scripts/build_kpi_nov_feed.py`, `website/kpi_nov.js`, `scripts/audit_kpi_nov.js` | Feed month follows the sell-in month; GA of another month is n/a (`ga_available`), policy / targets of November carried to December and labelled. |
| Landing | `website/app.js` | MTD Des card shows GA as n/a with a warning while no December GA file exists. Program Target tab labels the November carry-forward. |
| Tests | `scripts/render_check.js` | Period simulation uses the month after the latest real month. |

## 3 Dec 2026: FM Nov vs FM Okt in the portal and offline file
| Scope | Source | Change |
|---|---|---|
| Portal / offline bundle | `scripts/build_offline_html.py`, `portal/build.mjs`, `portal/site/index.html`, `scripts/verify_portal_alignment.js` | The frozen November close (`archive/2026-11`, GA to D29) is bundled next to October, fetched when FM Nov is chosen; alignment gate covers it. |

## 4 Dec 2026: Data refresh D3 and corrected GA November
| Scope | Source | Change |
|---|---|---|
| December feeds | `DAILY_DATA_MOBII/MOBO/MOBO_SALMO_202612` (3 Dec), PJP 3 Dec, ENDBAL 3 Dec | Sell-In, Demand, PJP, ENDBAL, KPI inputs at cut D3 (MTD Des vs LMTD Nov 1-3). |
| GA November | `rguga_daily_outlet_inner_202611.csv` and `rguga_daily_favloc_inner_202611.csv` (3 Dec 22:36, corrected, D30, 3ID back) | GA feeds November D30 (339,117 tagging rows, 423,775 site rows); November close re-frozen for `ga_feed` and `ga_site_feed` only; FM Nov vs FM Okt now carries GA D30. |
| Portal | `portal/site/index.html` | Refresh / deep link with `per=fmnov` loads the November close feeds (only `per=oct` was handled). |

## 7 Dec 2026: Data refresh D6 and first December GA
| Scope | Source | Change |
|---|---|---|
| December feeds | `DAILY_DATA_MOBII/MOBO/MOBO_SALMO_202612` (6 Dec), PJP 3-6 Dec, ENDBAL 6 Dec | Sell-In, Demand, PJP, ENDBAL, KPI inputs at cut D6 (MTD Des vs LMTD Nov 1-6). |
| GA December | `rguga_daily_outlet_inner_202612.csv`, `rguga_daily_favloc_inner_202612.csv` (D1-D5) | GA feeds December D5 (tagging 104,288, site 104,955 rows); month before = November from `rguga_daily_outlet_inner_202611.csv` (339,117, same as the frozen close). `build_ga_feed_month.py` reads the month before in the new layout. |
| KPI Nov | `scripts/build_kpi_nov_feed.py` | GA December now available against the November policy and targets (labelled). |
| Tests | `scripts/audit_kpi_nov.js`, `scripts/render_check.js` | GA gap must equal the GA of shared DSE names; Profil Outlet check tolerates rows without GA of the running month. |

## 8 Dec 2026: Data refresh D7, 3ID leading-zero ids
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612 (7 Dec), PJP 7 Dec, ENDBAL 7 Dec, GA D1-D6 | Cut D7 (GA D6). |
| Id format | `scripts/build_penjualan_feed.py`, `scripts/build_demand_feed.py` | 3ID ids padded with leading zeros in the new files are normalised; D1-D6 equals the 7 Dec publication exactly. |
| GA note | `rguga_daily_outlet_inner_202612.csv` | 77% of December D1-D6 GA is bulk; without bulk +8.8% vs November. |
| Test | `scripts/render_check.js` | KRO whitelist test picks a row with a brand id. |

## 9 Dec 2026: Data refresh D8
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612 (8 Dec), PJP 8 Dec, ENDBAL 8 Dec, GA D1-D7 | Cut D8 (GA D7); D1-D7 identical to the 8 Dec publication; frozen periods untouched. |

## 9 Dec 2026 (second run): GA Fav Locs revision
| Scope | Source | Change |
|---|---|---|
| GA site / location basis | Fav Locs 202612 (9 Dec 08:31) | D1-D7 revised from 163,652 to 177,851 GA (late IM3 rows); cut stays D7 (D8 incomplete). GA tagging, Sell-In, Demand, PJP, ENDBAL unchanged. |

## 11 Dec 2026: Data refresh D10
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612, PJP 9-10 Dec, ENDBAL 10 Dec, GA D1-D9 | Cut D10 (GA D9). Earlier days unchanged except SP Rp 0.1 jt and GA Fav Locs D1-D7 (+9,872). 64 new operator logins outside the master. Scorecard audit aligned with the app for a login with 0 planned outlet-days. Frozen periods untouched. |

## 12 Dec 2026: Data refresh D11
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612, PJP 11 Dec, ENDBAL 11 Dec | Cut D11; GA unchanged at D9 (no new file). D1-D10 identical to the 11 Dec publication; frozen periods untouched. IM3 visit file carries Outer Jakarta / West Java rows, filtered by the builder. |

## 14 Dec 2026: Data refresh D13 (Sell-In, Demand only)
| Scope | Source | Change |
|---|---|---|
| Sell-In, Demand | MOBII / MOBO / SALMO 202612 (13 Dec) | Cut D13; D1-D11 identical to the 12 Dec publication. |
| PJP, ENDBAL, GA | no new file | PJP D11, ENDBAL 11 Dec, GA D9 unchanged; GA MSISDN CSVs missing from `raw/GA`, GA builders not run. Frozen periods untouched. |

## 15 Dec 2026: Data refresh D14 (GA not updated)
| Scope | Source | Change |
|---|---|---|
| Sell-In, Demand, PJP, ENDBAL | MOBII / MOBO / SALMO 202612 (14 Dec), PJP 14 Dec, ENDBAL 14 Dec | Cut D14; PJP 12 and 13 Dec n/a (no export). Demand and PJP D1-D13 / D1-D11 identical to the 14 Dec publication; Sell-In late revisions of Rp 0.08 jt. |
| GA | none | GA CSVs still missing from `raw/GA`; GA feeds unchanged at D9. Frozen periods untouched. |

## 16 Dec 2026: Data refresh D15
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612, PJP 11-15 Dec, ENDBAL 15 Dec | Cut D15; PJP 12-13 Dec now available. Demand D1-D14 identical; Sell-In late revisions up to Rp 0.3 jt. GA unchanged at D9 (no CSV). |
| KRO feed | builder fix | Hybrid outlets outside the GA rows keep both brand ids (8 outlets had lost demand volume). |
| render_check | fix | `PER=fmnov` expects the November SP target (145,048). |
| GA feeds (16 Dec, addendum) | rguga_daily_outlet_inner / favloc_inner 202612; November from the frozen close | GA cut D9 -> D13 (D14 held as incomplete); D1-D9 unchanged. |

## 17 Dec 2026: Data refresh D16
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612, PJP 16 Dec, ENDBAL 16 Dec | Cut D16; earlier days unchanged (Saldo sell-in revisions under Rp 1 jt). GA unchanged at D13. PJP 16 Dec export looks partial (37.7% productive): re-export needed. |

## 18 Dec 2026: Data refresh D17
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612, PJP 17 Dec, ENDBAL 17 Dec | Cut D17; earlier days unchanged (Voucher revisions under Rp 0.4 jt). GA unchanged at D13. PJP 16 Dec export still partial: re-export needed. |

## 22 Dec 2026: Data refresh D21 (GA D19)
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612, PJP 19-21 Dec, ENDBAL 21 Dec | Cut D21; earlier days unchanged (Sell-In revisions under Rp 0.4 jt). PJP 18 Dec has no export (n/a); 16 Dec still partial. |
| GA feeds | rguga_daily_outlet_inner / favloc_inner 202612 | GA cut D13 -> D19 (D20 held as incomplete); 3ID D1-D13 revised by 1-4 GA. |
| Runner | `daily_update.py`, `generate_dse_visits_feed.py` | Visit file names accept a copy suffix (`_1`); GA step also runs for the MSISDN month file. |

## 23 Dec 2026: Data refresh D22
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612, PJP 18 and 22 Dec, ENDBAL 22 Dec | Cut D22; PJP 18 Dec now filled (was n/a). Earlier days unchanged (Sell-In revisions under Rp 0.7 jt). GA unchanged at D19 (no new file). PJP 16 Dec still partial. |

## 24 Dec 2026: Data refresh D23 (PJP D22, GA D19)
| Scope | Source | Change |
|---|---|---|
| December feeds | MOBII / MOBO / SALMO 202612, ENDBAL 23 Dec | Cut D23; earlier days unchanged (Sell-In revisions under Rp 0.1 jt). |
| PJP | `*_23_23.zip` | Held out: the IM3 file holds 24 Dec (8,066 rows), 3ID alone would halve 23 Dec. PJP stays D22. New switch `VISIT_EXCLUDE` in `daily_update.py`. |
| GA, KPI feed | - | GA unchanged at D19 (no new file); `kpi_nov_feed.js` left out of the commit (KPI December work in another session). |
