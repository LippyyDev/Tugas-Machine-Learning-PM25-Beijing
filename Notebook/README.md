# Notebook

| Berkas | Isi |
|---|---|
| `Tahap 2 EDA dan Praproses.ipynb` | Muat 12 stasiun, pisahkan 9 stasiun latih dan 3 stasiun uji, EDA, pembagian kronologis dengan satu batas waktu, validasi dari jam unik, fitur per stasiun, *baseline*, pemeriksaan kesesuaian desain (bagian 00 sampai 04), dan model lanjutan dengan *cross-validation* (bagian 05: fitur F1, *tuning* Ridge 5 nilai `alpha`, pembanding *random forest* dengan 6 konfigurasi, kepekaan terhadap *seed*, galat menurut rentang konsentrasi; data uji tidak dibuka). Bagian 06.1: percobaan memperbaiki *underestimation* di rentang tinggi (empat kandidat, kalibrasi). Bagian 06.2: *learning curve* Ridge dan RF. Bagian 07: pembekuan konfigurasi, waktu latih Ridge dan RF (sel 07.1b), dan evaluasi final (data uji dibuka satu kali lewat `buka_data_uji`). Bagian 08: Tahap 7 (kepentingan fitur dengan *permutation importance* berkelompok, analisis kesalahan menurut jam, musim, rentang konsentrasi dan stasiun, plot residual dan kalibrasi; bagian 08.3b memuat tabel kinerja per stasiun `t7_tabel_per_stasiun.csv` dari prediksi tersimpan tanpa membuka data uji lagi). Bagian 09: empat pertanyaan etis dan keterbatasan. Data uji dibuka satu kali lagi di 08.1 sebagai pengecualian protokol (tercatat di log). Akan digabung menjadi *notebook* akhir |

Cara menjalankan ada di `README.md` utama. *Notebook* mencari data di folder Google Drive, lalu `Data/Data Mentah` (dari akar repo atau dari folder ini), dan bila keduanya tidak ada mengunduh repo ini.

Keluarannya ditulis ke struktur yang sama dengan repo: grafik ke `Hasil/Gambar`, tabel ke `Hasil/Tabel`, fitur ke `Data/Data Olahan`. Di Google Drive, ketiga folder itu dibuat di bawah folder `Dataset PM25 Beijing`. Nama grafik dan tabel diawali `t2_` (tahap 2), `t4_` (tahap 4), atau `t5_` (tahap 5), `t6_` (tahap 6), atau `t7_` (tahap 7).

Berkas fitur yang dibuat: `fitur_latih.csv` (sekitar 77 MB) dan `fitur_uji.csv` (sekitar 27 MB). Keduanya tidak di-*commit* (lihat `.gitignore`). Menjalankan seluruh *notebook* memakan sekitar 3 menit pada 2 inti CPU. *Notebook* ini disimpan tanpa keluaran sel, jadi keluaran muncul setelah dijalankan.
