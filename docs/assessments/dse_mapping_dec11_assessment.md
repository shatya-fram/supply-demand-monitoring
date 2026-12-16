# Assessment · Mapping outlet ke DSE Desember (feedback 11 Des), 15 Des 2026

File baru di `raw/Catalogue`: `mapping_outlet_to_dse_feedback_11_des.xlsb` (upload 15 Des 21:02), satu sheet `Sheet1`, **14,983 baris = satu baris per outlet (pasangan IM3 + 3ID atau single)**. Kolom: Outlet ID IM3, Outlet ID 3ID, Remark Outlet (Paired 8,803 · Single IM3 3,803 · Single 3ID 2,377), **DSE IM3 Final**, **DSE 3ID Final** (login), PARTNER_TERRITORY, MICRO CLUSTER (36), BRANCH (7), `PJP_DESEMBER` (semua baris). Tidak ada nama DSE, nama outlet, DSO atau nomor telepon. DSO per MC tetap dari master (MC sama persis dengan master: **0 outlet pindah MC**). Assessment ini dibuat sebelum perubahan.

## 1. Perbandingan dengan master sekarang (29,175 outlet, 14,829 ber-DSE = PJP)

| Hal | Jumlah |
|---|---:|
| Baris file yang cocok ke outlet master | 14,812 |
| Baris file yang belum ada di master (hampir semua id `SH…`, outlet baru) | 171 |
| Outlet master non-PJP yang kini ber-DSE (masuk PJP Desember) | **985** |
| Outlet master yang DSE-nya berganti | **650** |
| Outlet master PJP yang **tidak ada** di file (keluar dari PJP Desember bila file dianggap daftar PJP lengkap) | **1,169** |
| Pasangan IM3-3ID di file / di master | 8,779 / 8,001 (1,232 pasangan baru, 52 dipasangkan ulang, 506 pasangan master tidak ada di file) |
| Outlet single di file yang di master berpasangan | 342 |
| Baris dengan DSE `0` (tanpa DSE) | 8 (6 di MC-GROGOL) |
| Id outlet dobel di file | 24 id IM3, 25 id 3ID (satu id di dua baris / DSE berbeda) |
| Selisih branch dengan master | hanya label (`KOTA BEKASI` vs `BEKASI`), tidak ada perubahan wilayah |

## 2. Roster DSE (rotasi Desember)

* 272 login DSE di file (IM3), 36 MC. Dari jumlah itu 233 sudah ada di DSE catalogue, 5 login numerik sudah di-alias lewat file target DSE November, dan **34 login baru** (kebanyakan seri `2613054xxx` dan `DSEIN125…129`).
* **35 DSE catalogue tidak ada lagi di file** (tidak punya outlet Desember). Per MC jumlah login baru dan DSE yang hilang hampir sama (Cakung 8 baru / 8 hilang, Batujaya 3 / 4, Mustika Jaya 3 / 3, Cikarang Barat 3 / 3, dan seterusnya): ini rotasi DSE, bukan penambahan MC.
* Ke-34 login baru **sudah aktif di feed kunjungan** (rencana 12-112 kunjungan per login), tetapi dibaca sebagai "login di luar master" (nama = login, PROMOTOR TOKO), jadi kunjungan mereka sekarang tidak masuk ukuran PJP. Nama orangnya tidak ada di file mana pun.

## 3. Rencana penerapan (belum dikerjakan saat assessment ini ditulis)

1. `build_master_hierarchy.py`: lapisan baru (setelah hierarki 18 Nov): kode DSE per outlet, MC, branch dan partner diambil dari file Desember; outlet yang ada di file tetapi belum di hierarki ditambahkan; pasangan (`dual_pairs.csv`) dan daftar login (`dse_sheet.csv`) mengikuti file.
2. Roster: login baru ditambahkan sebagai DSE dengan nama = login (sampai pemilik memberi nama), DSO / HoA dari MC; DSE yang tidak ada di file tetap di catalogue tanpa outlet.
3. Bangun ulang master, feed dan catalogue lewat rantai biasa (`apply_final_dse_mapping.py`, `daily_update.py`, dst.), lalu audit.

## 4. Asumsi yang perlu dikonfirmasi pemilik

1. File = **daftar PJP Desember yang lengkap**: 1,169 outlet yang sekarang ber-DSE dan tidak ada di file menjadi non-PJP (DSE UNASSIGNED; transaksinya tetap masuk total).
2. Nama DSE baru (34 login) belum ada; sementara nama = login.
3. 24 + 25 id dobel: dipakai baris pertama yang punya DSE.

## 5. Hasil penerapan (15 Des 2026, belum di-commit)

Kode: `build_master_hierarchy.py` (lapisan Desember: kode DSE, MC, branch, partner per outlet; pasangan; daftar login; satu 3ID per IM3 seperti satu IM3 per 3ID; roster baru ditambahkan ke `dse_master_hierarchy.csv` oleh `add_roster_rows`), `apply_final_dse_mapping.py` (PJP Desember = ada DSE; label NON November tidak lagi mencabut PJP), `build_dse_kpi_feed.py` (target DSE yang pergi diwarisi DSE baru di MC yang sama), `reattribute_ga_feed.py` (baru, lihat bagian 6), audit disesuaikan (`audit_dse_catalogue.py`, `audit_scorecard.js`, `render_check.js`).

| | Sebelum | Sesudah |
|---|---:|---:|
| Outlet master | 29,175 | 29,086 (pasangan baru menggabungkan beberapa baris) |
| Outlet PJP (ber-DSE) | 14,829 | **14,958** |
| Baris file vs DSE di master | - | **14,975 cocok, 0 beda, 0 tidak ada di master** |
| DSE di catalogue / visits feed | 272 | **306** (272 + 34 login baru, 271 punya outlet) |
| Pasangan IM3-3ID | 8,001 | 8,769 |

* 34 DSE baru bernama login (`2613054049`, `DSEIN126`, dan seterusnya) dan sekarang dibaca sebagai DSE (role DSE, AKTIF) di feed kunjungan, bukan PROMOTOR TOKO.
* 35 DSE lama tidak lagi punya outlet (tetap di catalogue sebagai AKTIF tanpa outlet).
* Target November (SP 145,048 pcs, OSA Rp 46.6 B) dipindah ke roster Desember: target DSE yang pergi diwarisi DSE baru di MC yang sama (dibagi rata); 3 DSE yang pergi tanpa penerus di MC-nya (MC-BEJI, MC-KELAPA GADING, MC-RENGASDENGKLOK) tidak punya penerus sehingga target SP di KPI feed 144,071 pcs. Tab Target Setting tetap menampilkan file target November apa adanya (145,048).
* KPI feed 271 DSE, KPI Nov 271 DSE.

## 6. Keterbatasan dan hal yang belum bisa

* **GA**: file MSISDN Desember belum ada di `raw/GA` (GA tetap D9), sehingga feed GA tidak bisa dibangun ulang; `reattribute_ga_feed.py` hanya memperbarui atribut baris GA yang ada (DSE, MC, branch, segmen, kunci outlet) dari master baru; angka GA tidak berubah. Saat file GA Desember datang, build GA normal menimpanya. Feed lokasi aktivasi (`ga_site_feed.js`) tidak dibangun ulang (DSE per site di kartu "Pemetaan kemasukan" masih mengikuti hierarki lama).
* **Audit**: `audit_kro.js` masih 4 selisih kecil (SP MTD feed 260,330 vs sumber 260,335; Voucher sell-out Rp 0.28 jt dari Rp 16.8 M; SSO), pola selisih kecil yang sudah pernah ada; belum dilacak penyebab pastinya.
* 1,169 outlet PJP lama yang tidak ada di file menjadi non-PJP (asumsi: file = daftar PJP Desember lengkap).
* Nama 34 DSE baru, serta nama DSO per MC yang berubah (DSO tetap dari master), perlu dikirim pemilik.

## Koreksi 16 Des 2026: jumlah outlet yang keluar dari PJP

Angka **1,169** di §1, §4 dan §6 **salah**. Dihitung ulang terhadap master sebelum perubahan: **544 outlet** yang sebelumnya ber-DSE tidak punya satu id pun di file Desember (750 baris per brand, `cso_lost_not_in_file` di `report.json`); 133 di antaranya milik DSE yang keluar dari roster. Hasil penerapan (PJP 14,958) tidak berubah.

Usulan pengganti per outlet (belum diterapkan): `data/catalogues/dse_replacement_proposal_dec2026.csv` (415 dari pengunjung Desember, 118 DSE terdekat di MC yang sama, 11 tanpa koordinat).
