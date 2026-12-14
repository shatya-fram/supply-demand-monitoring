# Deep link landing page: semua halaman laporan 02 (Supply & Demand)

Dasar: `https://shatya-fram.github.io/inner-jakarta-portal/#/sd/<halaman>?<sub-menu>&<filter>`

Link dibuka setelah login (link dipertahankan selama proses login). Isi setelah `?` sama dengan hash aplikasi Supply & Demand (`rtBuild` / `rtApply` di `website/app.js`); hanya nilai yang berbeda dari default yang ditulis.

Contoh dengan filter wilayah dan DSE:

```
https://shatya-fram.github.io/inner-jakarta-portal/#/sd/mb_ringkasan?rkTab=grossadd&gaTab=sga&pjTab=teritori&sa=SOUTH%20JAKARTA%20DEPOK&hoa=Roswida%20Sidauruk&mc=MC-KEBAYORAN&dse=MUHAMMAD%20ARIS%20MUNANDAR
```

## Filter (berlaku di semua halaman)

| Kunci | Arti | Contoh |
|---|---|---|
| `sa` | Area (branch) | `sa=SOUTH%20JAKARTA%20DEPOK` |
| `hoa` | Head of Area | `hoa=Roswida%20Sidauruk` |
| `mc` | MC | `mc=MC-KEBAYORAN` |
| `dse` | DSE | `dse=MUHAMMAD%20ARIS%20MUNANDAR` |
| `per` | Periode: `oct` (FM Okt vs FM Sep), `fmnov` (FM Nov vs FM Okt); kosong = periode berjalan | `per=fmnov` |

Spasi ditulis `%20`. Cara paling aman: buka halaman, atur filter, lalu pakai tombol **Salin link** di dalam laporan (menyalin alamat portal) atau salin address bar portal (selalu berisi deep link yang aktif).

## Halaman dan kunci sub-menu

Tambahkan `<kunci>=<nilai>` setelah `?` untuk membuka sub-menu tertentu; nilai tab dilihat dari address bar setelah mengklik tab itu.

| Menu | Link | Kunci sub-menu |
|---|---|---|
| Morning DSE Briefing | | |
| Overall Performance SA/MC | `#/sd/mb_overall` | |
| Ringkasan Performance | `#/sd/mb_ringkasan` | `rkTab`, `opdSec`, `ebTab`, `uarTab`, `gaTab`, `pjTab`, `poTab`, `opTab` |
| PJP Visit | `#/sd/mb_pjp` | `pjpTab`, `pjTab`, `pjpBasis`, `pjpMetric` |
| Penjualan ke Outlet | `#/sd/mb_penjualan` | `pjTab`, `sgaTab` |
| PT · Partner Distribusi | `#/sd/mb_partner` | `ptTab`, `ptBrand` |
| PT · Partner Territory Performance | `#/sd/mb_partner_perf` | `ppBrand`, `ppGroup`, `dkBasis`, `dkSpi` |
| KPI & Insentif November | `#/sd/mb_kpinov` | `knTab`, `knLevel`, `knBasis`, `knPro`, `dkOsa`, `dkSpi` |
| Demand Customer | `#/sd/mb_performance` | `poTab` |
| Gross Add | `#/sd/mb_grossadd` | `gaTab`, `gaBasis`, `gaBrand`, `gaSg`, `gaCover`, `sgaTab`, `gtSort`, `gsSrc`, `gaOutFmt`, `gaGraf` |
| Daily GA Trend | `#/sd/mb_gatrend` | `gaTab`, `gaBasis`, `gaBrand`, `gaSg`, `gaCover`, `gtDay`, `gtDt` |
| Outlet & KRO Management | `#/sd/mb_kro` | `kroTab`, `kroProd`, `kroMeas`, `kroMode`, `kroGroup`, `k360Min` |
| Program & Tipe Outlet | `#/sd/mb_program` | `kroProd`, `kroMeas`, `prg`, `prgMode`, `prgTab` (`harian`, `matrix`, `summary`, `target`, `bridge`, `dsf`), `pdTab`, `pdGroup`, `pmMetric`, `pmLevel`, `ptView`, `ptMode`, `ptCh`, `ptArea`, `smDim`, `smMetric` |
| END BALANCE Outlet | `#/sd/mb_endbal` | `ebTab` |
| UAR | `#/sd/mb_uar` | `uarTab` |
| Vanguard 5G · Briefing Pagi | `#/sd/mb_vanguard` | `vgTab`, `vgDay`, `vgLevel`, `vgStep` |
| Stok Outlet · Over / Par / Low | `#/sd/mb_stock` | `stTab`, `stProd`, `stLevel`, `stStat` |
| Opportunity | `#/sd/mb_opportunity` | `opTab` |
| Profil Outlet | `#/sd/mb_outlet` | `opQ` (kata kunci), `opSel` (kunci outlet) |
| Review Periode · MTD / LMTD / FM | `#/sd/mb_periods` | `prMetric`, `prScope`, `prMonth`, `prView` |
| **Katalog** | | |
| Manajemen Teritori | `#/sd/territory` | `terrBrand`, `terrFlag`, `terrSubView`, `iohStatus`, `iohMaster` |
| Peta Inner Jakarta | `#/sd/map` | |
| Program & Partisipasi Program | `#/sd/cat_program` | `kroProd`, `kroMeas`, `cpSel`, `cpPage` |
| Data & Pemetaan | `#/sd/data` | |
| **Konfigurasi** | | |
| Target Setting | `#/sd/cfg_target` | `cfTab`, `cfMonth`, `cfBrand`, `cfKg` |
| PJP Mapping | `#/sd/cfg_pjp` | `pmTab` |

Catatan:
- Halaman `terr`, `visits` (menu Monitoring) dinonaktifkan sementara di aplikasi. Link lama `brief`, `svd`, `sellin` otomatis membuka Overall Performance; `mb_program_daily` membuka `mb_program?prgTab=harian`.
- Link tanpa halaman (`#/sd`) membuka `mb_ringkasan`; `#/inner` membuka laporan 01 Inner Jakarta Performance.
- `uar` (`mb_uar`) tidak punya tombol sidebar sendiri; halaman ini ada sebagai tab di Ringkasan Performance (`rkTab=uar`) dan tetap bisa dibuka langsung lewat link.
- Tombol **Pintasan** di menu portal berisi 14 halaman utama; halaman lain dibuka lewat link di atas.
