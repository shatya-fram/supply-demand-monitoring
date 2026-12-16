# Assessment · Catalogue dan Whitelist Program 202612 (upload 16 Des 2026)

Belum ada yang diterapkan ke aplikasi. File: `raw/Catalogue/CATALAGUE_INNER_202612.xlsb` (pembanding `CATALAGUE_INNER_JAKARTA_202610.xlsb`) dan `Whitelist_Outlet_Program_202612.xlsb`. Sheet `IS Participant` memuat nomor HP dan email: tidak diimpor.

## 1. Sheet yang tidak berubah
`OUTLET IOH`, `IOH_Outlet`, `FINAL_20261020`, `im3`, `3id`, `PT` identik dengan Oktober; `Territory` beda 1 baris. Nama DSO / HoA per MC sama dengan catalogue Oktober (beda dengan aplikasi hanya ejaan).

## 2. Sheet `DSE` (roster Desember): 272 login, 271 nama
* **Semua 34 login baru kini bernama**; 10 di antaranya sudah cocok dengan nama operator MOBI.
* Nama berbeda pada 7 login: dua pergantian nyata (`DSEIN020` Irama Harefa → Muhammad Aldiansyah, `DSEIN024` Luthfi Fadhlur → Arif Darmawan), lima ejaan / singkatan.
* **Aplikasi menggabungkan orang yang berbeda**: login berikut bernama lain di file.

| Login | File | Aplikasi sekarang |
|---|---|---|
| 2613050947 (Pademangan) | Joko Widodo | Herry Apriyanto |
| 2613053632 (Cikarang Barat) | Sandi | Raja Mangku Alam Yando Pasoni (264 outlet, perlu dicek) |
| 2613053681 (Bekasi Utara) | Ahmad Jamaludin | Aan Kossunjaminara |
| 2613053633 (Cimanggis) | Novita Safitri | Susanto |
| DSEIN102 (Grogol) | Edi Warsono | orang sama, login lama `CSOBUANAJKB0041` |

Koreksi: Herry Apriyanto adalah **dua orang** (bukan satu dengan dua login seperti catatan 16 Des sebelumnya).
* Nama DSE yang "keluar" muncul lagi dengan login baru: Lukman Hakim (Cakung, 2613054114), Alfian Fardiansyah (2613053940, pindah ke Pondok Gede).

## 3. Sheet `Final DSE to Outlet`: bukan mapping Desember, jangan diterapkan
22.641 id outlet. Tidak satu pun login baru Desember dipakai, 70 login DSE yang sudah keluar masih dipakai, dan 14.493 dari 14.683 outlet sama dengan master sebelum mapping 11 Des. Untuk 544 outlet tanpa DSE, sheet ini memberi DSE pada 483, tetapi 474 di antaranya hanya DSE lama (bukan pengganti).

## 4. Sheet `Sheet3` (onboarding / penggantian DSE): 46 baris
25 pending rekrutmen (Cakung 8, Batujaya 4, Matraman 3, Cikarang Barat 3, Tegalwaru 2, lima MC lain masing-masing 1), 11 onboarding, 9 error / minta pindah lokasi, 1 not found.

## 5. Whitelist program 202612 vs aplikasi

| Program (file) | Outlet | Di aplikasi | Sama | Baru | Keluar |
|---|---:|---:|---:|---:|---:|
| SUWER (target GA 50 / 100 / 150; 159 tanpa target) | 935 | AVA 322 | 156 | 779 | 166 |
| MERATA (program baru) | 4,844 | tidak ada | | | |
| PROMOTOR | 235 | 228 | 228 | 7 | 0 |
| TOP PLAYER | 33 | 24 | 11 | 22 | 13 |
| DTU (id `DTUIN###`) | 65 | 331 (tipe outlet) | 0 | 65 | 331 |
| DSF | 62 | 167 | 43 | 19 | 124 |
| KAM | 583 | 88 | 76 | 507 | 12 |

Tidak ada sheet AVA, Tebus Murah atau KotKab. Pivot `SUMMARY` menghitung berbeda dari sheet daftar (Top Player 31, KAM 386).

## 6. Keputusan yang dibutuhkan
1. Terapkan nama DSE dan pisahkan lima login yang tergabung.
2. SUWER pengganti AVA? MERATA ditambahkan sebagai program? Tebus Murah dan KotKab dipertahankan?
3. DTU memakai 65 id `DTUIN###` atau tetap 331 outlet? DSF memakai daftar baru saja?
4. Target channel Desember belum ada di file ini.

## Diterapkan 16 Des 2026: nama DSE Desember (sheet DSE)

- Sumber: `data/catalogues/dse_names.csv`, ditulis oleh `scripts/dse_names.py` dari sheet `DSE` (dipakai `build_master_hierarchy.py`). Nama di sheet menang atas sumber lain; beda ejaan tetap memakai ejaan lama.
- 34 login baru diberi nama. DSEIN020 menjadi Muhammad Aldiansyah, DSEIN024 menjadi Arif Darmawan.
- Lima login yang tergabung dipisah: Joko Widodo, Sandi (Cikarang Barat), Ahmad Jamaludin, Novita Safitri; Edi Warsono tetap orang yang sama.
- Target DSE mengikuti login (kursi). Total target tidak berubah; di Pademangan 550 SP dibagi Joko Widodo dan Syarifah Fatimah (275 + 275).
- DSE yang digantikan dan tidak punya outlet maupun aktivitas tetap ada di katalog tanpa person id.
- Menu Target Setting masih menampilkan nama lama pada baris target Aan, Raja Mangku, dan Susanto Cimanggis (file target November belum diganti).
- TIDAK diterapkan: sheet "Final DSE to Outlet" (mapping lama) dan whitelist program 202612.
- Untuk dicek ke pemilik data: 184 outlet Sandi di Cikarang Barat hanya ber-ID 3ID; nama SANDI juga dipakai DSE Tambun.
