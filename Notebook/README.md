# Notebook

| Berkas | Isi |
|---|---|
| `Peramalan PM2.5 Beijing 24 Jam ke Depan.ipynb` | *Notebook* utama, tujuh tahap dengan urutan dan judul yang sama seperti presentasi (Slide 2 sampai 9, dengan slide 5 sebagai alur lengkap input sampai output). Tahap 1 sampai 5 hanya memakai data latih, data uji dibuka satu kali di Tahap 6. |
| `Eksplorasi Diagnosis Horizon.ipynb` | *Notebook* terpisah (27 sel) untuk Percobaan 6D: RMSE dan *learning curve* per horizon (1, 3, 6, 12, 24, 48 jam), batas atas dengan cuaca aktual jam target, dan taksiran variasi lokal. Hanya validasi, data uji dan stasiun uji dibuang dari memori sebelum fitur dibuat. Berdiri sendiri, tidak memakai variabel *notebook* utama. D4 dan D5 bocor secara desain dan hanya alat ukur. |
| `Eksplorasi Model dan Ensemble.ipynb` | *Notebook* terpisah (23 sel) untuk Percobaan 6E: 15 model tunggal (*ExtraTrees*, *kNN*, SVR, *Nystroem*+Ridge, *Bayesian Ridge*, MLP, *CatBoost*) dan rata-rata serta *stacking* berurutan pada F1, *learning curve*, dan uji kausalitas. Hanya validasi, berkas stasiun uji tidak dibaca dan baris sesudah batas data uji dibuang saat pemuatan. Berdiri sendiri, tidak memakai variabel *notebook* utama |
| `Eksplorasi Target dan Bobot.ipynb` | *Notebook* terpisah (30 sel) untuk Percobaan 6C: perlakuan target (selisih, log1p, akar kuadrat dengan koreksi balik), bobot sampel, loss (Huber, median), cakupan pelatihan (per stasiun, ID stasiun), dan *winsorizing* target latih, pada F1 tanpa mengubah fitur. Hanya validasi, berkas stasiun uji tidak dibaca dan baris sesudah batas data uji dibuang saat pemuatan. Berdiri sendiri, tidak memakai variabel *notebook* utama |

| Tahap | Slide | Isi singkat |
|---|---|---|
| 1. Rumusan masalah dan metrik | 2 | Rumusan, pengaturan, RMSE dan MAE |
| 2. Eksplorasi dan praproses | 3 | Muat 12 stasiun, sisihkan data uji dan 3 stasiun uji, EDA data latih, fitur dan target, pemotongan fitur, *pipeline* praproses (2.1 sampai 2.8) |
| 3. Skema validasi | 4 | Aturan pembagian dan *fold*, risiko kebocoran dan penjagaannya, penjaga pembukaan data uji, pemeriksaan desain 9/3, dasar keputusan nilai hilang (3.1 sampai 3.5) |
| 4. *Baseline* | 6 | *Naive forecast* di lima *fold* (4.1) |
| 5. Model lanjutan | 7 | Ridge dengan *tuning* `alpha`, pembanding *random forest* dengan 6 konfigurasi, perbandingan di lima *fold* (5.1 sampai 5.4) |
| 6. Evaluasi dan diagnosis | 8 | *Learning curve*, pembekuan konfigurasi, pembukaan data uji satu kali, pembacaan hasil (6.1 sampai 6.4) |
| 7. Analisis kesalahan dan etika | 9 | Kepentingan fitur (pengecualian protokol, tercatat di log), galat menurut jam, musim, rentang, dan stasiun, residual, empat pertanyaan etis dan keterbatasan (7.1 sampai 7.6) |

**Catatan 6 Des 2026:** bagian "Eksplorasi pasca-tahap 6" (Percobaan 1 sampai 5: *lag* dan *rolling*, siklik dan kalender, TEMP dikurangi DEWP, interaksi musim, stasiun tetangga) dan bagian 5.5 "Cara membaca hasil dan keterbatasannya" dihapus dari *notebook* utama atas permintaan penulis. *Notebook* utama kini berhenti di bagian 7.6 Etika (79 sel). Pada hari yang sama, sel gambar RMSE dan MAE per kelompok (6.4), sel gambar kepentingan fitur (7.1), serta bagian Ringkasan angka kunci di akhir dihapus; tabel kepentingan fitur tetap dihitung di 7.1. Tabel dan grafik hasilnya (awalan `x1_`, `x2_`, `xd_`, `x_musim_`, `xn_`) tetap ada di `Hasil/Tabel` dan `Hasil/Gambar`, dan kode serta keluaran selnya masih bisa dibaca di riwayat Git (sebelum *commit* penghapusan ini).

**Tambahan 5 Des 2026 (6A):** `Eksplorasi GB Tertala.ipynb`, *notebook* terpisah (notebook utama tidak diubah). Menguji *gradient boosting* yang disetel (LightGBM, XGBoost, HistGradientBoosting) dengan validasi bersarang: *early stopping* dan pemilihan konfigurasi hanya di validasi dalam, bukan *fold* validasi luar. Memuat hanya 9 stasiun latih (berkas tiga stasiun uji tidak dibaca). Dijalankan dari folder `Notebook` dengan `FOLDER_DATA` menunjuk `Data/Data Mentah`, sekitar 15 menit pada 4 inti. Hasil: tidak ada konfigurasi yang mengalahkan Ridge (lihat `Laporan/Percobaan Mengatasi Underfitting.md`).

Susunan ini menggantikan penomoran lama 00 sampai 09 (keputusan penulis, 1 Des 2026). Penyederhanaan 1 Des 2026: bagian yang tidak punya padanan di slide dibuang (statistik deskriptif, nilai ekstrem, keterbatasan skema, catatan penutup, pola harian dan musiman, korelasi, perbandingan antarstasiun, kepekaan *seed*, galat menurut rentang di validasi, dan percobaan memperbaiki *underestimation*). Tabel hasilnya tetap ada di `Hasil/Tabel` tetapi tidak lagi dibuat *notebook* ini. Kode model dan angka yang dipakai bagian lain tidak diubah.

Cara menjalankan ada di `README.md` utama. *Notebook* mencari data di folder Google Drive, lalu `Data/Data Mentah` (dari akar repo atau dari folder ini), dan bila keduanya tidak ada mengunduh repo ini.

Keluarannya ditulis ke struktur yang sama dengan repo: grafik ke `Hasil/Gambar`, tabel ke `Hasil/Tabel`, fitur ke `Data/Data Olahan`. Di Google Drive, ketiga folder itu dibuat di bawah folder `Dataset PM25 Beijing`. Nama grafik dan tabel diawali `t2_` sampai `t7_`. Awalan itu mengikuti penomoran kerja sebelumnya, jadi `t6_` memuat diagnosis (6.1) dan `t7_` memuat evaluasi final di data uji (6.4) serta analisis kesalahan (Tahap 7).

Berkas fitur yang dibuat: `fitur_latih.csv` (sekitar 77 MB) dan `fitur_uji.csv` (sekitar 27 MB). Keduanya tidak di-*commit* (lihat `.gitignore`). Menjalankan seluruh *notebook* memakan beberapa menit pada 2 inti CPU (eksekusi 1 Des 2026 sekitar 14 menit sebelum penyederhanaan, kini lebih singkat). *Notebook* ini disimpan beserta keluaran selnya dari eksekusi penuh 1 Des 2026 (*Restart & Run All*, tanpa galat), supaya bisa dibaca tanpa menjalankan ulang.

**Tambahan 5 Des 2026 (6D):** `Eksplorasi Diagnosis Horizon.ipynb` dijalankan bersih dari awal (tanpa menyunting *notebook* utama). Lihat bagian 6D di `Laporan/Percobaan Mengatasi Underfitting.md`.

**Tambahan 5 Des 2026 (6E):** `Eksplorasi Model dan Ensemble.ipynb` dijalankan bersih dari awal (sekitar 45 menit pada 4 inti, tanpa menyunting *notebook* utama). Lihat bagian Percobaan 6E di `Laporan/Percobaan Mengatasi Underfitting.md`.

**Tambahan 5 Des 2026 (6C):** `Eksplorasi Target dan Bobot.ipynb` dijalankan bersih dari awal (sekitar 20 menit pada 4 inti, tanpa menyunting *notebook* utama). Lihat bagian Percobaan 6C di `Laporan/Percobaan Mengatasi Underfitting.md`.

**Tambahan 5 Des 2026 (6B):** `Eksplorasi Jaringan Saraf.ipynb` (38 sel, *notebook* utama tidak disunting). Hasil percobaan (sekitar 2 jam CPU pada 4 inti, satu utas per proses) disimpan di `Hasil/Tabel/x6b_*.csv` dan dimuat otomatis. `ULANG_PERCOBAAN=1` menghitung ulang semuanya, dan sel cek reproduksi mencocokkan dua potongan hasil. Perlu `torch` (CPU). Hanya membaca baris sebelum batas data uji dari 9 stasiun latih. Lihat Percobaan 6B di `Laporan/Percobaan Mengatasi Underfitting.md`.
