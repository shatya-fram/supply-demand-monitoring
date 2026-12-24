# KPI DSE Desember 2026: asesmen kebijakan dan data (24 Des 2026)

Sumber: empat slide pemilik (KPI DSE Des 2026, Ringkasan DSE, simulator use case 1 dan 2).

## 1. Yang berubah dibanding November

| Hal | November | Desember |
|---|---|---|
| Standar outlet SP Data >= 5 pcs (urban / rural) | 30 / 25 | **35 / 30** |
| Effective Call | 70%, produktif ÷ outlet dikunjungi (keputusan 20 Nov) | **50%, outlet mapping efektif (unik) ÷ outlet mapping** |
| Ad-hoc dalam Effective Call | semua dihitung | **maks 1 outlet per hari** |
| Booster | 1-30 November | **1-31 Desember** |

Sama: bobot 30 / 35 / 35, tarif dan batas OSA, SP, GA dan double GA, minimum Rp 75.000, indeks kepatuhan, maks
Rp 3,25 Jt KPI + Rp 500 Rb booster.

## 2. Data

- Sell-in, PJP dan GA berjalan sudah Desember; feed KPI sebelumnya memakai kebijakan November sementara.
- Target DSE dan Target KPI IE Desember tidak ada di `raw/`: target November tetap dipakai.
- **ONO** (outlet baru: masuk PJP, tidak dihitung sebagai pembagi): tidak ada daftar atau penanda ONO di `raw/`
  (katalog 202612, hierarki 18 Nov, mapping 11 Des, whitelist 202612 sudah diperiksa). Semua outlet mapping masih
  menjadi pembagi, sehingga EC outlet baru bisa sedikit lebih rendah dari seharusnya.
- Recharge pelanggan GA tetap belum ada (booster Subs 1st Recharge n/a).

## 3. Cara hitung Effective Call Desember

`efektif` = outlet mapping DSE yang pada minimal satu hari bulan berjalan punya transaksi (SP atau voucher pcs > 0,
atau saldo >= Rp 75.000; baris IM3 dan 3ID satu outlet digabung per hari).

- Hari PJP: outlet ada di beat plan hari itu (dikunjungi).
- Outlet yang efektifnya hanya dari kunjungan ad-hoc: paling banyak satu outlet tambahan per hari
  (dipasangkan hari-outlet secara maksimal, sehingga hasilnya tidak bergantung urutan).
- Pembagi = outlet master (PJP) DSE. Ukuran kumulatif, tidak di-pro-rata.
- Aturan "ad-hoc hanya untuk mengisi stok" otomatis terpenuhi karena hanya kunjungan bertransaksi yang dihitung.
- Nama DSE ganda dipisah per MC.

## 4. Asumsi yang perlu dikonfirmasi

1. "Outlet Fix PJP Urban 17 / Rural 12" tidak jelas perannya dalam rumus; **tidak dipakai** dalam perhitungan.
2. Definisi EC Desember mengikuti slide dan menggantikan keputusan 20 Nov (produktif ÷ dikunjungi) **hanya untuk
   KPI DSE Desember**. Halaman lain (Overall Performance, DSE Productivity, heatmap) tidak berubah.
3. Minimum Rp 75.000 tetap untuk saldo saja (keputusan 13 Nov).
4. Simulator use case 1 dan 2 masih berlabel November (standar 30, EC 70%); dipakai hanya untuk memeriksa tarif.
5. Tier booster tidak ditampilkan di slide Desember: tarif dan syarat November dipakai.
6. Scorecard HoA / DSO / DSP belum ada kebijakan Desember: versi November dipakai.
7. Penutupan November (`per=fmnov`) tetap memakai kebijakan November.

## 5. Kontrak feed

`policy.version = des2026`, `policy.month_label`, `policy.dse.compliance.ec.basis = 'mapping'`;
`dses[pid].ec_m` (outlet efektif aturan Desember) dan `ec_map` (pembagi). Feed tanpa `basis` (beku November)
tetap dihitung dengan aturan 18 Nov.

## 6. Pewarisan target GA (perintah pemilik, 24 Des)

- Target GA DSE yang keluar diwariskan ke penggantinya di MC yang sama, dibagi rata, sama seperti SP dan OSA
  (`build_dse_kpi_feed.py`, field `ga_tgt`). Status Hybrid DSE baru mengikuti target warisannya.
- **Bug lama ikut diperbaiki**: empat baris target tanpa nama dicari lewat nama sehingga MC-CAKUNG dan
  MC-CIBARUSAH mewarisi nilai baris lain (+692 pcs SP). Sekarang dicocokkan lewat id login; target SP / OSA
  9 DSE berubah (juga di DSE Productivity).
- Total region: target file dikurangi 3 baris tanpa pengganti (MOH IQBAL, JUANA, Laraswati: MC-nya tidak punya
  DSE tanpa target; GA 1.055, SP 1.670). DSE tanpa target GA: ROI MARTIN, NURIL ANWAR.
