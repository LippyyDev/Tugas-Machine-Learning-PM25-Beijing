# Percobaan Mengatasi *Underfitting*

Beberapa cara dicoba untuk menurunkan galat prediksi PM2.5 24 jam ke depan. Tidak satu pun menurunkan RMSE secara bermakna. Perbaikan terbaik hanya sekitar 0,8 dari 72,83, jauh di bawah simpangan baku RMSE antar *fold* yang sekitar 19. Dugaannya, galat itu berasal dari terbatasnya informasi pada fitur, bukan dari model yang kurang kuat. Ini belum terbukti.

Semua angka disalin dari keluaran *notebook* masing-masing, tanpa angka baru. Percobaan dijalankan pada validasi berurutan (5 *fold*, `gap=24`, fitur F1 29 kolom, Ridge `alpha=1000`, RF konfigurasi beku) dan bukan hasil final. Data uji dan tiga stasiun uji tidak dibuka.

**Cara membaca kurva.** Sumbu x adalah persen data latih (yang terbaru) yang dipakai, sumbu y adalah RMSE (µg/m³, makin rendah makin baik). Garis putus-putus adalah galat pada data latih, garis tegas galat pada data validasi, dan pita adalah sd antar *fold*. S0 di bawah adalah acuan: kurva percobaan yang tidak lebih rendah dari S0 berarti tidak ada perbaikan.

## Ringkasan
Pembanding (S0): Ridge 72,83 dan RF 72,91. Angka di kolom RMSE adalah RMSE validasi, makin rendah makin baik.

| Percobaan | Yang diuji | RMSE validasi | Kategori |
|---|---|---|---|
| 1 | *Lag* dan *rolling*: PM2.5 beberapa jam lalu dan rata-rata bergulirnya | Ridge 73,10 sampai 74,27; RF 72,81 sampai 73,31 | Ubah fitur |
| 2 | Siklik dan kalender: pola jam, hari, bulan | Ridge 73,06 sampai 73,48; RF 73,11 sampai 74,28 | Ubah fitur |
| 3 | `TEMP` dikurangi `DEWP`: ukuran kelembapan udara | Ridge 72,83; RF 73,01 | Ubah fitur |
| 4 | Interaksi musim: model berperilaku beda tiap musim | Ridge 73,09 sampai 73,62; RF 73,09 sampai 73,98 | Ubah fitur dan pisah data per musim |
| 5 | Stasiun tetangga: PM2.5 stasiun lain sebagai fitur | Ridge 72,48 sampai 72,72; RF 72,89 sampai 73,08 | Ubah fitur (data lintas stasiun) |
| 6A | *Gradient boosting*: pohon bertahap, lebih lentur | LightGBM terpilih 72,89; pemilihan bersarang 74,00 sampai 74,41 | Model baru |
| 6B | Jaringan saraf (MLP, GRU, TCN) | MLP 72,66 sampai 75,45; GRU 74,82 sampai 76,04; TCN 79,47 sampai 84,17; MLP horizon bantu 72,11 sampai 73,07 | Model baru |
| 6C | Target, bobot, *loss*: mengubah cara belajar | Terbaik c3 Ridge 72,35 dan RF 72,55; k1 pasca-hoc Ridge 72,22; log1p sekitar 79 | Ubah cara belajar |
| 6D | Diagnosis per jam ke depan dan batas atas bila cuaca t+24 diketahui (bocor secara desain, hanya alat ukur) | Lihat keterangan di bawah | Diagnosis, bukan perbaikan |
| 6E | *Ensemble*: rata-rata beberapa model | Tunggal terbaik MLP 72,20; E1 Ridge+RF 72,00; E2 +MLP 71,86 | Model baru dan gabungan |

Pada 6D, *skill* Ridge turun dari 0,94 (h=1) ke 0,20 (h=24) dan 0,05 (h=48). Dengan cuaca aktual t+24 (bocor, bukan kinerja model), RMSE h=24 turun dari 72,83 ke 60,36 (Ridge) dan dari 72,91 ke 61,51 (RF).

## S0: fitur awal (acuan)
**Yang dicoba:** tidak ada tambahan. Ini fitur dasar yang menjadi pembanding semua percobaan: Ridge 72,83, RF 72,91, dan tebakan sederhana (*naive*) 86,82.

![Learning curve S0](../Hasil/Gambar/t6_02_learning_curve.png)

## Percobaan 1: *lag* dan *rolling*
**Yang dicoba:** menambah PM2.5 beberapa jam lalu dan rata-rata bergulirnya. **Hasil:** Ridge 73,10 sampai 74,27, RF 72,81 sampai 73,31. Tidak membaik, celah latih-validasi justru melebar.

![Learning curve Percobaan 1](../Hasil/Gambar/x1_02_learning_curve_lag_rolling.png)

## Percobaan 2: siklik dan kalender
**Yang dicoba:** menambah pola jam, hari, dan bulan. **Hasil:** Ridge 73,06 sampai 73,48, RF 73,11 sampai 74,28. Tidak membaik. F1 sudah memuat siklik jam, hari, dan bulan, jadi yang diuji hanya tambahannya.

![Learning curve Percobaan 2](../Hasil/Gambar/x2_02_learning_curve_siklik_kalender.png)

## Percobaan 3: `TEMP` dikurangi `DEWP`
**Yang dicoba:** menambah ukuran kelembapan udara (suhu dikurangi titik embun). **Hasil:** Ridge 72,83, RF 73,01. Tidak membaik.

![Learning curve Percobaan 3](../Hasil/Gambar/xd_02_learning_curve_temp_dewp.png)

## Percobaan 4: interaksi musim
**Yang dicoba:** membuat model berperilaku beda di tiap musim. **Hasil:** Ridge 73,09 sampai 73,62, RF 73,09 sampai 73,98. Tidak membaik.

![Learning curve Percobaan 4](../Hasil/Gambar/x_musim_02_learning_curve.png)

## Percobaan 5: stasiun tetangga
**Yang dicoba:** memakai PM2.5 stasiun lain sebagai fitur. **Hasil:** Ridge 72,48 sampai 72,72, RF 72,89 sampai 73,08. Hanya Ridge membaik kecil (+0,35 dan +0,13), setara selisih akibat memilih `alpha` lain (0,31). Fitur ini butuh PM2.5 stasiun lain saat prediksi, sehingga makna "stasiun uji tidak terlihat" berubah, dan belum diuji di stasiun uji.

![Learning curve Percobaan 5](../Hasil/Gambar/xn_02_learning_curve_tetangga.png)

## Percobaan 6A: *gradient boosting*
**Yang dicoba:** model pohon bertahap yang lebih lentur (LightGBM, XGBoost, HGB) dengan pemilihan konfigurasi di dalam tiap *fold*. **Hasil:** LightGBM terpilih 72,89, pemilihan bersarang 74,00 sampai 74,41. Kapasitas lebih besar hanya menurunkan galat latih (66,97 menjadi 60,37), sehingga celah melebar.

![Learning curve Percobaan 6A](../Hasil/Gambar/gb_01_learning_curve_lgbm_vs_ridge_rf.png)

## Percobaan 6E: *ensemble*
**Yang dicoba:** merata-ratakan beberapa model. **Hasil:** rata-rata Ridge+RF (E1) 72,00, dan ditambah MLP (E2) 71,86, lawan Ridge 72,83. E1 membaik 0,83 di 5 dari 5 *fold*, tetapi ada 19 pembanding pada validasi yang sama, jadi keyakinan rendah bahwa selisihnya bertahan di data baru.

![Learning curve Percobaan 6E](../Hasil/Gambar/x6e_02_learning_curve_model_ensemble.png)

## Percobaan lain
Percobaan 6B (jaringan saraf), 6C (target, bobot sampel, *loss*), dan 6D (diagnosis per horizon dan batas atas cuaca) juga dicoba (angkanya ada di tabel ringkasan) tetapi tidak dijabarkan per percobaan di bawah karena lebih sulit dijelaskan singkat. Tidak ada yang menurunkan RMSE secara bermakna: 6B dan 6C hanya memberi selisih kecil yang tidak meyakinkan (+0,6 sampai +0,7), dan 6D adalah diagnosis, bukan perbaikan. Rinciannya ada di versi lengkap catatan ini (riwayat git), `Notebook/` dan `Hasil/`.

## Kesimpulan
* **Tidak ada perbaikan bermakna.** Yang lolos aturan baca (selisih positif, lebih besar daripada sd selisih berpasangan, dan membaik di minimal 4 dari 5 *fold*) hanya +0,13 sampai +1,0, kecil dibanding sd antar *fold* sekitar 19. Keyakinan tinggi bahwa tidak ada perbaikan besar (di atas 1 µg/m³), sedang untuk efek di bawah 1.
* **Dugaan batas informasi pada 24 jam, belum terbukti.** Model lebih lentur tidak membantu, dan celah Ridge kecil (5,86), jadi bukan *overfitting*. Konfigurasi tidak disetel per horizon dan hanya tiga keluarga model dicoba.
* **Kelemahan.** Validasi yang sama dipakai berkali-kali, sehingga ada risiko seleksi. Hiperparameter tidak ditala ulang dan umumnya hanya satu *seed*.
* **Status.** Eksplorasi validasi, bukan hasil final. Data uji tidak dibuka. Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah.
