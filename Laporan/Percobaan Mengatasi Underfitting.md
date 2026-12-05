# Percobaan Mengatasi *Underfitting*

Catatan singkat eksplorasi pasca-tahap 6. Semua angka berasal dari keluaran *notebook* (Percobaan 1: sel 87 sampai 95, commit `fcaa9ad` dan `3fc1f07`; Percobaan 2: sel 96 sampai 103; Percobaan 3: sel 104 sampai 111; Percobaan 4: sel 112 sampai 118; Percobaan 5: sel 119 sampai 125; Percobaan 6C di *notebook* terpisah `Eksplorasi Target dan Bobot.ipynb`; Percobaan 6D di *notebook* terpisah `Eksplorasi Diagnosis Horizon.ipynb`). Ini eksplorasi, bukan hasil final. Data uji dan ketiga stasiun uji tidak dibuka.

## 1. Latar
*Learning curve* Ridge (`alpha=1000`) dan *random forest* (`min_samples_leaf=200`) mendatar sejak 50 persen data latih, dengan RMSE validasi sekitar 72,8 sampai 72,9. Pembacaan 6.1 menyebutnya cenderung *underfitting* atau keterbatasan informasi fitur pada horizon 24 jam, dan penyetelan hiperparameter tidak mengubah pola itu.

![Learning curve Ridge dan random forest pada fitur awal (S0)](../Hasil/Gambar/t6_02_learning_curve.png)

*Gambar 1. Learning curve fitur awal (S0), rata-rata dan sd antar fold, validasi berurutan waktu.*

Yang tampak pada Gambar 1: RMSE latih naik dan RMSE validasi turun seiring bertambahnya data, lalu keduanya mendatar sejak sekitar 50 persen data latih (pada Ridge, validasi sempat naik di 25 persen sebelum turun). Kurva validasi tetap jauh di atas kurva latih dan berada di bawah garis *naive*. Pita sd antar *fold* lebar dan saling menutupi, sehingga selisih kecil antar titik tidak bisa dibaca sebagai perbedaan.

## 2. Percobaan 1: fitur *lag* dan *rolling* tambahan
Fitur tambahan berupa *rolling mean* dan *rolling sd* PM2.5, riwayat PM2.5 lebih panjang, serta *lag*, *rolling mean*, dan *rolling sd* lima ko-polutan. Hanya validasi berurutan (5 *fold*, `gap=24`), tanpa penyetelan baru, dan uji kausalitas fitur memberi 0 ketidakcocokan dari 36 titik potong.

| Himpunan fitur | Jumlah | RMSE validasi Ridge | RMSE validasi RF |
|---|---|---|---|
| S0 awal | 29 | 72,83 | 72,91 |
| S1 + *sd* dan riwayat panjang PM2.5 | 36 | 73,10 | 72,81 |
| S2 + *lag*, *mean*, *sd* ko-polutan | 84 | 73,70 | 73,31 |
| S3 semua | 91 | 74,27 | 73,06 |

*Learning curve* ulang untuk S0, S1, dan S3 (S2 tidak dihitung): RMSE validasi tetap mendatar sejak 50 persen data. Celah latih dan validasi melebar, Ridge dari 5,86 (S0) menjadi 8,73 (S3) dan RF dari 14,35 menjadi 17,23, karena RMSE latih turun sedangkan RMSE validasi tidak.

![Learning curve S0, S1, dan S3 pada Ridge dan random forest](../Hasil/Gambar/x1_02_learning_curve_lag_rolling.png)

*Gambar 2. Learning curve S0 dibanding S1 dan S3 (rata-rata 5 fold, data uji tidak dibuka).*

Yang tampak pada Gambar 2: kurva validasi S0, S1, dan S3 hampir berimpit dan mendatar sejak sekitar 50 persen data, baik pada Ridge maupun RF. Kurva latih S3 berada paling bawah, sehingga jaraknya ke kurva validasi paling lebar (celah 8,73 untuk Ridge dan 17,23 untuk RF, dibanding 5,86 dan 14,35 pada S0). Fitur tambahan menurunkan galat latih, bukan galat validasi.

## 3. Percobaan 2: fitur siklik dan kalender
Fitur *F1* ternyata sudah memuat siklik jam, hari dalam pekan, dan bulan pada harmonik pertama, jadi yang diuji adalah tambahan di luar itu: hari dalam tahun, harmonik kedua jam, harmonik kedua dan ketiga hari dalam pekan (K1, 8 fitur), serta kalender berupa akhir pekan, libur nasional hari kerja, hari kerja pengganti, pekan Tahun Baru Imlek, dan musim pemanas 15 November sampai 15 Maret (K2, 5 fitur). Semua fitur hanya fungsi dari stempel waktu jam *t*, tanpa kalender hari target (t+24). Hanya validasi berurutan (5 *fold*, `gap=24`), tanpa penyetelan baru. Baseline S0 direproduksi lebih dulu (Ridge 72,83 dan RF 72,91), dan uji kausalitas memberi 0 ketidakcocokan dari 40 titik potong.

| Himpunan fitur | Jumlah | RMSE validasi Ridge | RMSE validasi RF |
|---|---|---|---|
| S0 awal | 29 | 72,83 | 72,91 |
| K1 + siklik tambahan | 37 | 73,06 | 74,25 |
| K2 + kalender | 34 | 73,21 | 73,11 |
| K3 semuanya | 42 | 73,48 | 74,28 |

Tidak ada selisih yang positif terhadap S0. Selisih terbesar adalah 1,36 (RF K3, memburuk), kecil dibanding sd RMSE antar *fold* yang sekitar 19. Ridge K1 lebih buruk di 5 dari 5 *fold*, tetapi hanya sekitar 0,23. *Learning curve* S0, K1, K2, K3 tetap mendatar sejak 50 persen data. Celah latih dan validasi pada RF melebar dari 14,35 (S0) menjadi 18,46 (K1) dan 18,38 (K3), sedangkan K2 hampir tidak berubah (14,80). Pada Ridge celah naik dari 5,86 menjadi 6,31, 6,65, dan 7,14.

![Learning curve S0, K1, K2, K3 pada Ridge dan random forest](../Hasil/Gambar/x2_02_learning_curve_siklik_kalender.png)

*Gambar 3. Learning curve S0 dibanding K1, K2, K3 (rata-rata 5 fold, data uji tidak dibuka).*

Yang tampak pada Gambar 3: kurva validasi keempat himpunan hampir berimpit dan mendatar sejak sekitar 50 persen data pada Ridge dan RF. Pada RF kurva latih K1 dan K3 berada paling bawah sehingga celahnya paling lebar, sedangkan kurva K2 berimpit dengan S0. Titik 25 persen pada Ridge sangat tidak stabil di semua himpunan, termasuk S0, dan tidak ditafsirkan.

Satu catatan pembacaan: aturan baca 1 pada *learning curve* terpenuhi hanya untuk RF K2 (penurunan 2,41 dengan sd 2,38), padahal penurunan itu lebih kecil daripada S0 (2,62) dan dataran akhirnya lebih tinggi. Itu perbedaan sd yang tipis, bukan bukti data tambahan membantu.

## 4. Percobaan 3: fitur TEMP dikurangi DEWP
Satu fitur baru, selisih suhu dan titik embun pada jam *t* (`TEMP` dikurangi `DEWP`, °C), diturunkan dari dua kolom yang sudah ada di 29 fitur awal. Petunjuknya dari Wu dan Qu (2026, *Environmental Monitoring and Assessment*) yang baru dibaca dari abstrak, jadi statusnya usulan dan **belum terverifikasi**; percobaan ini tidak menguji klaim makalah itu. Sel di *notebook*: bagian XD.0 sampai XD.5, di bawah bagian X2. Hanya validasi berurutan (5 *fold*, `gap=24`), Ridge `alpha=1000` dan RF konfigurasi beku 6.2, tanpa penyetelan baru, data uji tidak dibuka. T0 mereproduksi Tahap 5 (72,83 dan 72,91) dan *learning curve* 6.1. Uji potong deret memberi 0 ketidakcocokan dari 36 titik.

| Himpunan fitur | Jumlah | RMSE validasi Ridge | RMSE validasi RF (seed 42) |
|---|---|---|---|
| T0 awal | 29 | 72,83 | 72,91 |
| T1 + `TEMP` dikurangi `DEWP` | 30 | 72,83 | 73,01 |

Penurunan RMSE T1 terhadap T0 (positif berarti membaik): Ridge 0,00 (sd selisih 0,01; membaik di 2 dari 5 *fold*), RF −0,10 (sd selisih 0,32; membaik di 2 dari 5 *fold*). Sebagai ukuran derau RF, dua *seed* lain memberi +0,06 (3 dari 5 *fold*) dan +0,04 (3 dari 5 *fold*), jadi tanda selisih berganti antar *seed*. Aturan baca tidak terpenuhi.

![Learning curve T0 dan T1 pada Ridge dan random forest](../Hasil/Gambar/xd_02_learning_curve_temp_dewp.png)

*Gambar 4. Learning curve fitur awal (T0) dibanding fitur awal ditambah TEMP dikurangi DEWP (T1), rata-rata 5 fold, data uji tidak dibuka.*

Yang tampak pada Gambar 4: kurva T0 dan T1 hampir berimpit pada Ridge dan RF, dan mendatar sejak sekitar 50 persen data. Celah latih-validasi pada 100 persen data tidak berubah (Ridge 5,86 pada keduanya, RF 14,35 pada keduanya).

* **Tidak terbukti membantu.** Selisih rata-rata Ridge 0,00 dan RF −0,10, keduanya jauh di bawah sd RMSE antar *fold* (sekitar 19) dan tidak terbedakan dari derau *seed* RF.
* **Dugaan, belum terbukti:** `TEMP` dikurangi `DEWP` adalah kombinasi linear dari dua kolom yang sudah ada, sehingga pada Ridge ia praktis tidak menambah informasi. Pada RF, tidak ada tanda manfaat di validasi ini, tetapi percobaan ini tidak membuktikan penyebabnya.
* **Keterbatasan:** validasi yang sama sudah dipakai berkali-kali, hiperparameter RF tidak ditala ulang, hanya tiga *seed* RF, dan hanya satu bentuk fitur (selisih, bukan kelembapan relatif atau interaksi lain).

## 5. Percobaan 4: interaksi musim
Galat uji lebih besar di musim dingin (RMSE Ridge 106,2) daripada musim panas (39,0), tetapi itu pengamatan pada data uji yang sudah dibuka, jadi hanya dipakai untuk memilih pertanyaan dan tidak dianggap bukti. Pertanyaannya diuji hanya di validasi: apakah indikator musim dikalikan fitur lain, atau model terpisah per musim, menurunkan RMSE validasi. Musim dari bulan jam *t* (dingin Des sampai Feb, semi Mar sampai Mei, panas Jun sampai Agu, gugur Sep sampai Nov), dikunci sebelum dijalankan. Interaksi dibentuk setelah imputasi dan skala di dalam tiap *fold*. Sel di *notebook*: bagian XM.1 sampai XM.6, sel 112 sampai 118. Validasi berurutan (5 *fold*, `gap=24`), Ridge `alpha=1000` dan RF konfigurasi beku 6.2, tanpa penyetelan baru, data uji tidak dibuka. S0 mereproduksi Tahap 5 (72,83 dan 72,91) dan *learning curve* 6.1.

| Himpunan fitur | Jumlah | RMSE validasi Ridge | RMSE validasi RF |
|---|---|---|---|
| S0 awal | 29 | 72,83 | 72,91 |
| M1 + indikator musim | 33 | 73,10 | 73,09 |
| M2 M1 + musim × `PM2.5`, `PM2.5_lag24`, `PM2.5_rata24j` | 45 | 73,51 | 73,30 |
| M3 M1 + musim × `TEMP`, `WSPM` | 41 | 73,09 | 73,14 |
| M4 M1 + semua interaksi | 53 | 73,47 | 73,30 |
| P model terpisah per musim | 29 per model | 73,62 | 73,98 |

Semua selisih terhadap S0 negatif (memburuk), antara −0,17 dan −1,07, dan paling banyak 2 dari 5 *fold* yang membaik. Aturan baca tidak terpenuhi untuk himpunan mana pun. Di musim dingin sendiri tidak ada perbaikan (selisih RMSE vs S0, Ridge M2 −1,18 dan M4 −1,09; RF −0,71 dan −0,71). Pada *fold* 3 dan 5, satu-satunya yang punya musim dingin di data latih dan validasi, hasilnya sama (Ridge −1,3 sampai −1,9, RF −0,5 sampai −1,0; dihitung sesudah melihat hasil, jadi eksploratif). *Learning curve* S0, M2, M3, M4 mendatar sejak 50 persen data. Celah latih dan validasi melebar di kelima *fold*: Ridge +1,50, +0,82, +1,53 dan RF +0,93, +0,51, +1,07 untuk M2, M3, M4 terhadap S0.

![Learning curve S0, M2, M3, M4 pada Ridge dan random forest](../Hasil/Gambar/x_musim_02_learning_curve.png)

*Gambar 5. Learning curve S0 dibanding M2, M3, M4 (rata-rata 5 fold, data uji tidak dibuka).*

Yang tampak pada Gambar 5: kurva validasi keempat himpunan hampir berimpit dan mendatar sejak sekitar 50 persen data, pada Ridge dan RF. Kurva latih M2 dan M4 sedikit di bawah S0, jadi celahnya sedikit lebih lebar. Titik 25 persen pada Ridge tidak stabil di semua himpunan, termasuk S0, dan tidak ditafsirkan.

* **Tidak terbukti membantu.** Dugaan bahwa hubungan fitur dan target berbeda menurut musim tidak didukung di validasi ini (keyakinan tinggi untuk "tidak membaik", sedang untuk penjelasannya).
* **Galat musim dingin bercampur dengan skala.** Di validasi, RMSE Ridge S0 92,43 di musim dingin dan 47,34 di musim panas, tetapi rata-rata PM2.5 juga 91,9 lawan 63,3. Relatif terhadap *naive*, rasionya justru terkecil di musim dingin (0,80, lawan 0,88 di musim panas dan gugur). Tafsiran yang lebih sederhana, belum diuji lebih jauh: galat besar di musim dingin terutama karena tingkat PM2.5 dan episode ekstrem lebih tinggi, bukan karena struktur hubungannya berbeda.
* **Keterbatasan:** musim dingin hanya ada di validasi *fold* 1, 3, 5, dan data latih *fold* 1 tidak memuat musim dingin sama sekali, sehingga uji interaksi musim dingin hanya bermakna di *fold* 3 dan 5. Model P hanya melayani 12,7 persen baris validasi *fold* 1 (sisanya model global). Validasi yang sama sudah dipakai berkali-kali, hiperparameter RF dan `alpha` tidak ditala ulang untuk 33 sampai 53 fitur, hanya satu *seed*, dan F1 sudah memuat `bulan_sin` dan `bulan_cos`.

## 6. Percobaan 5: fitur stasiun tetangga
**Perubahan makna "stasiun uji tidak pernah terlihat" (dibaca dulu).** Fitur tetangga membutuhkan deret PM2.5 stasiun lain pada saat inferensi. Untuk stasiun uji (Dingling, Wanliu, Shunyi), model dengan fitur ini hanya bisa dijalankan bila ada sensor tetangga yang berjalan, jadi pertanyaan yang dijawab berubah dari "lokasi yang tidak punya informasi apa pun dari jaringan" menjadi "lokasi baru yang dikelilingi stasiun yang sudah dikenal". Percobaan ini **tidak menguji** hal itu. Seluruhnya di 9 stasiun latih dengan validasi berurutan, dan tiap stasiun target memakai 8 stasiun latih lainnya sebagai tetangga (dirinya sendiri dikecualikan). Data uji dan stasiun uji tidak dibuka, bahkan koordinat stasiun uji tidak dipakai. Bila fitur ini dipakai kelak, uji di stasiun uji harus ditulis ulang sebagai uji dengan tetangga, dan stasiun uji tidak boleh menjadi tetangga satu sama lain kecuali dinyatakan.

**Rancangan.** Dari deret PM2.5 tetangga, hanya sampai jam *t*: nilai pada jam *t*, *lag* 3 dan 24 jam, rata-rata 6 dan 24 jam (lima kolom). Tiga varian dikunci sebelum dijalankan: N1 rata-rata 8 tetangga, N2 tetangga terdekat (urutan jarak dari koordinat perkiraan, belum terverifikasi), N3 tetangga berkorelasi tertinggi (dipilih ulang di tiap *fold* hanya dari jam latih *fold* itu). Sel di *notebook*: bagian XN.0 sampai XN.6, sel 119 sampai 125. Validasi berurutan (5 *fold*, `gap=24`), Ridge `alpha=1000` dan RF konfigurasi beku 6.2, tanpa penyetelan baru. S0 mereproduksi Tahap 5 (72,83 dan 72,91) dan *learning curve* 6.1. Tiga uji kausalitas (pemotongan deret, nilai sesudah *T* diacak, dan deret stasiun target diacak) memberi 0 ketidakcocokan.

| Himpunan fitur | Jumlah | RMSE validasi Ridge | RMSE validasi RF |
|---|---|---|---|
| S0 awal | 29 | 72,83 | 72,91 |
| N1 S0 + rata-rata 8 tetangga | 34 | 72,48 | 72,94 |
| N2 S0 + tetangga terdekat | 34 | 72,72 | 73,08 |
| N3 S0 + tetangga berkorelasi tertinggi | 34 | 72,71 | 72,89 |

Pada Ridge, N1 membaik +0,349 (sd selisih 0,191, membaik di 5 dari 5 *fold*: +0,23, +0,23, +0,27, +0,34, +0,68) dan N3 +0,128 (sd 0,107, 5 dari 5), jadi keduanya memenuhi aturan baca secara teknis. N2 +0,115 lawan sd 0,117 tidak memenuhi. Pada RF tidak ada yang memenuhi (−0,168 sampai +0,023, membaik di 1 sampai 3 dari 5 *fold*). Rata-rata tetangga pada jam *t* berkorelasi 0,937 dengan PM2.5 stasiun target pada jam *t* di data latih, jadi fitur baru sebagian besar mengulang informasi yang sudah ada di F1. Perbaikan terbesar (0,35) adalah 0,5 persen dari RMSE dan sekitar 2 persen dari sd RMSE antar *fold* (sekitar 19). Sebagai pembanding, memperbesar `alpha` Ridge S0 ke 10.000 (sensitivitas di luar grid 5.1) sudah menurunkan RMSE ke 72,52 (0,31), dan dengan `alpha` terbaik masing-masing himpunan selisih N1 terhadap S0 menjadi 0,30. Celah latih dan validasi Ridge tidak berubah (5,86 S0; 5,70 N1; 5,82 N2; 5,81 N3). Pada RF celah melebar sedikit (14,35 menjadi 15,70, 15,00, 14,78) karena RMSE latih turun (58,56 menjadi 57,25 pada N1) sedangkan RMSE validasi tidak.

![Learning curve S0, N1, N2, N3 pada Ridge dan random forest](../Hasil/Gambar/xn_02_learning_curve_tetangga.png)

*Gambar 6. Learning curve S0 dibanding N1, N2, N3 (rata-rata 5 fold, data uji dan stasiun uji tidak dibuka).*

Yang tampak pada Gambar 6: kurva validasi keempat himpunan hampir berimpit pada Ridge dan RF dan mendatar sejak sekitar 50 persen data. Kurva latih RF untuk N1 sedikit di bawah S0, jadi celahnya sedikit lebih lebar. Titik 25 persen pada Ridge tidak stabil di semua himpunan, termasuk S0, dan tidak ditafsirkan.

* **Kelemahan utama: tidak bisa dipakai tanpa data tetangga**, dan maknanya berubah untuk uji di stasiun lain (lihat paragraf pertama). Bila stasiun uji harus berdiri sendiri, percobaan ini tidak memberi apa pun.
* **Perbaikan sangat kecil dan hanya pada Ridge.** Tidak menembus RMSE sekitar 72,8 secara berarti dan sebanding dengan selisih akibat memilih `alpha` lain. Keyakinan tinggi bahwa tidak ada perbaikan besar, dan sedang untuk perbaikan kecil sebesar 0,1 sampai 0,35 (validasi yang sama sudah dipakai berkali-kali dan lima *fold* tidak cukup untuk membedakannya dari derau).
* **Pemilihan tetangga tidak berpengaruh jelas.** N1 lebih baik daripada satu tetangga pada Ridge, dan tidak ada urutan yang konsisten pada RF. Koordinat untuk N2 adalah perkiraan dan belum terverifikasi. Tetangga berkorelasi tertinggi berubah antar *fold* pada Changping, Dongsi, Guanyuan, dan Nongzhanguan.
* **Keterbatasan:** hiperparameter RF dan `alpha` tidak ditala ulang untuk 34 fitur, hanya satu *seed*, dan hanya PM2.5 tetangga yang diuji (bukan ko-polutan atau cuaca tetangga, dan bukan semua tetangga sebagai kolom terpisah).

## Percobaan 6A: gradient boosting tertala
**Pertanyaan.** Apakah *gradient boosting* dengan kapasitas yang dikontrol sungguh-sungguh menemukan konfigurasi yang menurunkan RMSE validasi **dan** mempersempit celah latih-validasi, dibandingkan Ridge `alpha=1000` (72,83) dan RF beku (72,91) pada fitur F1 (29 fitur)? Kurva yang berdekatan saja bukan keberhasilan: Ridge sudah berdekatan (celah relatif 0,08) pada galat yang sama. Kurva dihitung membaik hanya bila aturan baca perbaikan terpenuhi (rata-rata penurunan RMSE positif, lebih besar daripada sd selisih berpasangan, dan turun di minimal 4 dari 5 *fold*) dan celah relatif tidak lebih dari 0,2.

**Rancangan.** *Notebook* terpisah `Notebook/Eksplorasi GB Tertala.ipynb` (notebook utama tidak diubah). Data uji dan berkas tiga stasiun uji tidak dibaca. F1, *fold* luar (5 *fold*, `gap=24`), imputer median dan *scaler* per *fold* sama dengan Tahap 5, dan sel pemeriksa memastikan *naive* 86,82 dan Ridge 72,83 tereproduksi. Uji kausalitas pemotongan deret: 36 titik potong, 0 ketidakcocokan. **Validasi bersarang:** *early stopping* dan pemilihan konfigurasi hanya memakai validasi dalam, yaitu 20% jam terbaru dari data latih tiap *fold* luar (dengan *gap* 24 jam), tidak pernah *fold* validasi luar yang dilaporkan. Grid dikunci sebelum dijalankan: LightGBM 20 konfigurasi (`num_leaves` 2 sampai 32, `min_child_samples` 200 dan 2000, `reg_lambda` 10 dan 100), XGBoost 6 (`max_depth` 2, 3, 5, `min_child_weight` 200 dan 2000), HistGradientBoosting 8 (`max_leaf_nodes` 4 sampai 31, `min_samples_leaf` 200 dan 2000). Tetap: `learning_rate=0,03`, `subsample=0,5`, `colsample_bytree=0,5`, `reg_alpha=0`, satu *seed*. Semua angka berasal dari eksekusi bersih *notebook*.

| Cara memilih | LightGBM | XGBoost | HGB |
|---|---|---|---|
| Rentang RMSE validasi luar semua konfigurasi | 72,88 sampai 74,66 | 72,98 sampai 74,42 | 73,50 sampai 74,26 |
| **Pemilihan bersarang** (tiap *fold* memilih dari validasi dalam), RMSE validasi luar | **74,33** | **74,00** | **74,41** |
| Selisih terhadap Ridge (sd selisih), *fold* membaik | −1,49 (2,62), 1 dari 5 | −1,16 (2,56), 1 dari 5 | −1,58 (1,24), 1 dari 5 |
| Celah relatif pada pemilihan bersarang | 0,192 | 0,191 | 0,191 |

Satu konfigurasi LightGBM yang dipilih dari RMSE dalam rata-rata (`num_leaves=32`, `min_child_samples=2000`, `reg_lambda=100`, jumlah pohon per *fold* 160, 155, 79, 355, 275): RMSE validasi **72,89 ± 19,91**, RMSE latih 60,37, celah relatif 0,172. Selisih terhadap Ridge −0,05 (sd selisih 1,45, membaik di 2 dari 5 *fold*), terhadap RF +0,02 (sd 0,73, 2 dari 5). Aturan baca tidak terpenuhi di keduanya. Angka terendah di seluruh grid (72,88, LightGBM `num_leaves=32`, `min_child_samples=2000`, `reg_lambda=10`) dipilih dari skor validasi luar sehingga optimistis, dan tetap tidak di bawah Ridge.

![Learning curve Ridge, random forest, dan LightGBM terpilih](../Hasil/Gambar/gb_01_learning_curve_lgbm_vs_ridge_rf.png)

*Gambar 6A-1. Learning curve Ridge, random forest, dan LightGBM terpilih (rata-rata 5 fold, data uji dan stasiun uji tidak dibuka).*

Pada 100 persen data: RMSE latih/validasi Ridge 66,97/72,83 (celah relatif 0,080), RF 58,56/72,91 (0,197), LightGBM 60,37/72,89 (0,172). Boosting hanya menurunkan galat latih dibandingkan Ridge (66,97 menjadi 60,37) tanpa menurunkan galat validasi, jadi celah melebar tanpa keuntungan. Aturan 1 tidak terpenuhi pada LightGBM (penurunan 50 ke 100 persen 2,58 lawan sd selisih 2,88), seperti pada Ridge dan RF.

![Kurva iterasi LightGBM](../Hasil/Gambar/gb_02_kurva_iterasi.png)

*Gambar 6A-2. RMSE latih dan validasi luar menurut jumlah pohon (rata-rata 5 fold, deskriptif, tidak dipakai memilih).*

Kurva iterasi memperlihatkan kapan "seimbang" berubah menjadi *overfitting*. Konfigurasi terpilih: validasi luar terendah 72,55 pada iterasi 117 (hanya 0,28 di bawah Ridge, dipilih dari skor luar sehingga optimistis), lalu naik ke 75,79 pada iterasi 1500 sementara latih turun ke 47,62 (celah relatif 0,372). Konfigurasi kontras kapasitas tinggi di luar grid (`num_leaves=64`, `min_child_samples=20`, tanpa regularisasi): terendah 75,12 pada iterasi 63, lalu 78,56 dengan latih 23,09 (celah 0,706). Sensitivitas pada konfigurasi terpilih: tiga *seed* memberi 72,89; 73,10; 72,97 (rentang 0,21), nilai kosong dibiarkan (*native* NaN LightGBM) 73,08, target log1p 78,69, akar kuadrat 74,38, dan *loss* Huber 74,60. Semuanya tidak lebih baik daripada acuan.

* **Kelemahan utama.** (1) Validasi luar yang sama sudah dipakai berkali-kali, jadi tidak ada angka di sini yang kinerja akhir. (2) Validasi dalam mencakup satu rentang musim dan berbeda jauh dari validasi luar (RMSE dalam sekitar 64 sampai 65 lawan sekitar 73 di luar), sehingga pemilihan berisik, terutama di *fold* 1 yang validasi dalamnya hanya sekitar 8.300 baris. Itu kemungkinan sebab pemilihan bersarang lebih buruk 1,2 sampai 1,6 dibanding konfigurasi tetap (dugaan, belum diuji terpisah). (3) Satu *seed* di grid, jumlah pohon dari validasi dalam dipakai ulang pada data latih yang lebih besar tanpa penyesuaian, dan grid kecil (20, 6, 8 konfigurasi). (4) Tidak diuji pada stasiun uji dan tidak dengan fitur selain F1.
* **Hasil.** Tidak ada konfigurasi *gradient boosting* yang memenuhi aturan baca perbaikan terhadap Ridge maupun RF, dan tidak ada yang menurunkan RMSE validasi luar di bawah 72,83. Kurva "seimbang" yang dicapai (celah relatif 0,13 sampai 0,2 pada 72,6 sampai 73) setara dengan Ridge, bukan lebih baik. Menaikkan kapasitas hanya melebarkan celah (*overfitting*). Keyakinan tinggi bahwa tuning *gradient boosting* tidak memberi perbaikan di atas sekitar 0,3 µg/m³ pada F1 dan horizon 24 jam, dan sedang untuk efek yang lebih kecil, karena lima *fold* dan satu *seed* tidak cukup untuk menolaknya.
* **Konsekuensi.** Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah. Berkas: `Notebook/Eksplorasi GB Tertala.ipynb`, `Hasil/Tabel/gb_tabel_*.csv`, `Hasil/Gambar/gb_01_*.png`, `gb_02_*.png`.
## 6D. Percobaan 6D: diagnosis per horizon dan batas atas
Pertanyaan: kurva 24 jam yang mendatar pada RMSE sekitar 72,8 itu karena model kurang lentur (*high bias*), atau karena informasi yang tersedia memang tidak cukup (batas informasi)? Percobaan ini tidak mencoba fitur atau model baru untuk menurunkan RMSE. Ia mengukur, memakai tiga diagnosis (D3, D4, D5), dari mana galat 24 jam berasal. Semuanya ada di *notebook* terpisah `Notebook/Eksplorasi Diagnosis Horizon.ipynb` (27 sel, dijalankan bersih dari awal); *notebook* utama tidak disunting. Hanya validasi berurutan (5 *fold*, `TimeSeriesSplit` dengan `gap` sama dengan horizon *h*), 9 stasiun latih. Data uji dan tiga stasiun uji dibuang dari memori sebelum fitur dibuat. Ridge `alpha=1000` dan RF konfigurasi beku 6.2 dipakai apa adanya, **tanpa disetel ulang untuk horizon lain**. Pemeriksaan: fitur F1 identik dengan atau tanpa data sesudah *T* (2 stasiun), dan h=24 mereproduksi Tahap 5 (Ridge 72,83, RF 72,91; `assert` di sel).

**Kelemahan dulu.** (1) Konfigurasi beku dipilih untuk h=24, jadi hasil di horizon lain bukan yang terbaik untuk horizon itu (RF `min_samples_leaf=200` jelas terlalu kasar di h=1). (2) *Fold* tiap horizon sedikit bergeser karena batas jam latih dan `gap` mengikuti *h*, dan sd RMSE antar *fold* besar (3,5 di h=1 sampai 21 di h=48). (3) Validasi yang sama sudah dipakai berkali-kali, jadi ini eksplorasi. (4) D4 dan D5 **bocor secara desain**: nilai pada jam target t+h tidak ada saat prediksi dibuat, hasilnya hanya alat ukur dan tidak boleh dilaporkan sebagai kinerja model. (5) Satu *seed*.

### D3. RMSE dan *learning curve* per horizon
Fitur F1 (29 fitur, hanya info sampai jam *t*), target PM2.5 pada t+h. *Naive* = PM2.5 jam *t*. *Skill* = 1 dikurangi (RMSE model / RMSE tebakan rata-rata latih) kuadrat, rata-rata per *fold*: fraksi varians yang dijelaskan dibanding tebakan konstan.

| Horizon (jam) | *Naive* | Tebakan rata-rata latih | Ridge latih | Ridge validasi (sd) | Rasio ke *naive* | *Skill* | RF latih | RF validasi (sd) | Rasio ke *naive* | *Skill* |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 19,67 | 81,28 | 21,05 | 19,42 (3,49) | 0,988 | 0,94 | 22,09 | 22,60 (7,33) | 1,149 | 0,92 |
| 3 | 38,38 | 81,17 | 37,02 | 36,79 (7,84) | 0,959 | 0,79 | 36,59 | 37,96 (10,44) | 0,989 | 0,78 |
| 6 | 54,48 | 81,07 | 48,92 | 50,36 (11,72) | 0,924 | 0,61 | 46,85 | 50,85 (13,81) | 0,933 | 0,61 |
| 12 | 71,72 | 81,09 | 59,81 | 63,48 (15,82) | 0,885 | 0,39 | 54,79 | 63,65 (17,64) | 0,888 | 0,39 |
| 24 | 86,82 | 81,12 | 66,97 | 72,83 (19,38) | 0,839 | 0,20 | 58,56 | 72,91 (19,40) | 0,840 | 0,20 |
| 48 | 105,03 | 81,31 | 71,89 | 79,38 (20,99) | 0,756 | 0,05 | 60,09 | 81,02 (21,54) | 0,771 | 0,01 |

![RMSE dan rasio terhadap naive menurut horizon](../Hasil/Gambar/x6d_01_rmse_per_horizon.png)

*Gambar 7. RMSE validasi, RMSE latih, dan rasio terhadap* naive *menurut horizon (rata-rata 5* fold*, fitur F1).*

![Learning curve Ridge dan RF per horizon](../Hasil/Gambar/x6d_02_learning_curve_per_horizon.png)

*Gambar 8.* Learning curve *per horizon (rata-rata dan sd antar* fold*, validasi berurutan waktu,* gap *sama dengan horizon).*

Yang tampak: (a) RMSE naik hampir lurus dengan horizon, sedangkan *skill* turun dari 0,94 (h=1) ke 0,20 (h=24) dan 0,05 (h=48, RF 0,01). Pada h=24 model hanya menjelaskan sekitar seperlima varians dibanding tebakan konstan. (b) *Naive* pada h=24 (86,82) bahkan lebih buruk daripada tebakan rata-rata latih (81,12), dan Ridge mengalahkan *naive* di 5 dari 5 *fold* untuk h=3 sampai 48 (4 dari 5 di h=1), sedangkan RF di 5 dari 5 *fold* untuk h=6 sampai 48 (3 dari 5 di h=3 dan 2 dari 5 di h=1). (c) **Kurva mendatar di semua horizon, termasuk h=1 yang sehat**: pada h=1 Ridge sudah mendekati *persistence* dengan RMSE latih dan validasi berdekatan (21,05 lawan 19,42), jadi "mendatar" saja tidak membedakan *underfitting* dari model yang sudah selesai belajar. Aturan 1 (penurunan 50 ke 100 persen melebihi sd selisih) tidak terpenuhi di 11 dari 12 kombinasi, hanya RF h=48 (2,30 lawan sd 1,01). (d) Celah latih-validasi melebar dengan horizon, terutama pada RF (0,51 di h=1, 14,35 di h=24, 20,93 di h=48; celah relatif RF 0,197 di h=24 dan 0,258 di h=48), sedangkan Ridge tetap kecil (5,86 di h=24, 7,49 di h=48). RMSE latih sendiri tinggi di h=24 (66,97 Ridge, 58,56 RF), jadi bukan model yang menghafal.

### D4. Batas atas: cuaca aktual pada jam target (bocor secara desain)
Ditambahkan kolom CSV pada jam t+h (bukan prakiraan): U1 angin (`WSPM`, sin dan cos arah angin), U2 `TEMP`, `DEWP`, `PRES`, U3 semua itu, U4 U3 ditambah `RAIN`. Ridge dan RF beku, plus satu pemeriksaan *gradient boosting* ringan (`HistGradientBoostingRegressor`, 150 iterasi, tidak disetel). U0 = F1 saja (sama dengan D3, dicek `assert`). Penurunan = RMSE U0 dikurangi RMSE varian, h=24.

| Himpunan | Ridge RMSE (penurunan; sd selisih) | RF RMSE (penurunan; sd selisih) | *Gradient boosting* RMSE (penurunan; sd selisih) |
|---|---|---|---|
| U0 F1 saja | 72,83 | 72,91 | 74,26 |
| U1 + angin t+24 | 69,24 (3,59; 2,74) | 67,90 (5,01; 4,51) | 67,80 (6,47; 3,88) |
| U2 + `TEMP`, `DEWP`, `PRES` t+24 | 60,60 (12,24; 4,71) | 62,43 (10,49; 6,67) | 59,37 (14,89; 8,45) |
| U3 + semua cuaca t+24 | 60,36 (12,47; 4,94) | 61,51 (11,40; 7,31) | 59,02 (15,24; 8,89) |
| U4 + `RAIN` | 60,35 (12,49; 4,94) | 61,55 (11,36; 7,15) | 58,75 (15,51; 8,96) |

Semua varian membaik di 5 dari 5 *fold* untuk ketiga model. Hampir seluruh penurunan datang dari `TEMP`, `DEWP`, `PRES` (U2), angin menambah sedikit, `RAIN` tidak menambah apa pun. *Gradient boosting* tanpa cuaca lebih buruk (74,26) daripada Ridge, jadi model yang lebih lentur dengan F1 saja tidak menurunkan galat.

Penurunan U3 menurut horizon (RMSE F1 dikurangi RMSE F1 ditambah cuaca t+h, Ridge; RF dalam kurung):

| Horizon | 1 | 3 | 6 | 12 | 24 | 48 |
|---|---|---|---|---|---|---|
| Penurunan RMSE | 0,09 (0,02) | 1,33 (0,76) | 4,13 (3,10) | 8,61 (7,61) | 12,47 (11,40) | 14,85 (15,30) |
| Penurunan relatif (%, Ridge) | 0,5 | 3,6 | 8,2 | 13,6 | 17,1 | 18,7 |

![Batas atas cuaca aktual pada h=24 dan learning curve dengan cuaca](../Hasil/Gambar/x6d_03_batas_atas_cuaca.png)

*Gambar 9. Kiri: RMSE validasi h=24 untuk U0 sampai U4 (bocor, bukan model). Kanan:* learning curve *h=24 tanpa (U0) dan dengan (U3) cuaca aktual.*

*Learning curve* h=24 dengan U3: Ridge latih 54,34 dan validasi 60,36 (celah 6,03), RF latih 49,30 dan validasi 61,51 (celah 12,22). Berbeda dari U0, kurva validasi **terus turun** dari 50 ke 100 persen data (Ridge 67,04 ke 60,36, turun 6,68 dengan sd selisih 12,64 sehingga aturan 1 tidak terpenuhi karena satu-dua *fold* tidak stabil; RF 69,14 ke 61,51, turun 7,63 lawan sd 6,78, aturan 1 terpenuhi tipis). Pada U0 penurunannya hanya 1,39 dan 2,62.

### D5. Taksiran galat lantai dari variasi lokal (bocor secara desain)
Satu-satunya metode yang bisa dipertahankan: untuk tiap stasiun, regresi Ridge (`alpha=1`, satu model per stasiun, dilatih per *fold*) dari PM2.5 **aktual** 8 stasiun latih lain pada jam t+h yang sama, tanpa riwayat PM2.5 stasiun itu sendiri. Bila prakiraan regional sempurna, yang tersisa adalah variasi yang tidak dibagi antar stasiun (sumber lokal, derau sensor). Hasil (rata-rata ± sd antar 5 *fold*; tidak bergantung pada *h* karena memakai nilai jam target): 23,30 ± 5,40 pada h=24, 23,32 pada h=1, 23,39 pada h=6, 23,47 pada h=48. Per stasiun (h=24): terendah 15,89 (Guanyuan), tertinggi 32,34 (Changping) dan 31,45 (Huairou). Menambahkan statistik PM2.5 tetangga (rata-rata, median, minimum, maksimum) pada jam t+24 ke F1 (V1) memberi RMSE 26,94 (Ridge) dan 28,22 (RF); menambah cuaca aktual juga (V3) hampir tidak mengubahnya (26,77 dan 28,14).

![Taksiran galat lantai dibanding model sah](../Hasil/Gambar/x6d_04_taksiran_lantai.png)

*Gambar 10. RMSE validasi* naive*, Ridge F1 yang sah, dan taksiran D5 menurut horizon.*

**Ini bukan lantai galat yang ketat.** Pada h=1 taksiran itu (23,32) justru lebih buruk daripada Ridge F1 yang sah (19,42), karena ia tidak memakai riwayat stasiun sendiri. Jadi 23 paling tepat dibaca sebagai taksiran atas untuk komponen variasi lokal saja. Metode lain (mengacak data latih, kapasitas sangat tinggi) tidak dipakai karena tidak valid sebagai taksiran derau.

### Pembacaan dan keyakinan
* **Kurva 24 jam dengan F1 terbatas informasi, bukan terbatas kapasitas model** (keyakinan sedang sampai tinggi). Dasarnya empat hal yang searah: model yang lebih lentur dengan F1 tidak membantu (*gradient boosting* tanpa penyetelan 74,26 di sini, yang disetel dengan validasi bersarang pada Percobaan 6A juga tidak mengalahkan Ridge, dan RF Tahap 5 dengan `min_samples_leaf` lebih kecil lebih buruk, 74,32 pada `leaf=10`); celah Ridge kecil (5,86) sehingga bukan *overfitting*; *skill* menurun mulus dengan horizon sampai hampir nol di h=48; dan begitu informasi meteorologi jam target diberikan, RMSE turun 12 sampai 15 µg/m³ di semua model dan kurva validasi kembali turun terhadap jumlah data (pada Ridge penurunan itu tidak stabil antar *fold*). Penurunan terbesar tumbuh dengan horizon (0,09 di h=1 sampai 12,47 di h=24 dan 14,85 di h=48), jadi informasi yang hilang di horizon panjang sebagian besar adalah meteorologi masa depan.
* **Kurva tidak akan "seimbang pada galat rendah" hanya dengan data CSV.** Kurva Ridge sebenarnya sudah seimbang dalam arti celah kecil (5,86), tetapi pada galat tinggi. Bahkan dengan cuaca aktual yang tidak mungkin diketahui, RMSE hanya turun ke sekitar 59 sampai 62, masih jauh di atas taksiran variasi lokal sekitar 23. Selisih sekitar 36 sampai 39 µg/m³ itu adalah keadaan regional yang tidak tertangkap cuaca jam target maupun model ini (emisi, pengangkutan antar wilayah, proses kimia), atau keterbatasan model yang tidak diuji di sini. Keyakinan sedang, karena hanya tiga keluarga model dan tanpa penyetelan.
* **Batas atas 12 sampai 15 µg/m³ bersifat optimistis.** Cuaca aktual pada jam yang sama berpasangan langsung dengan PM2.5 jam itu (kelembapan dan titik embun, pelapisan atmosfer), yang tidak sepenuhnya bisa diperoleh dari prakiraan, dan prakiraan nyata punya galat sendiri. Jadi perbaikan yang realistis dari prakiraan cuaca eksternal lebih kecil dari angka ini. Seberapa kecil tidak diuji di sini (butuh data prakiraan di luar CSV, dan itu keputusan penulis, bukan percobaan ini).
* **Tidak ada klaim bahwa model final boleh memakai fitur t+h.** D4 dan D5 hanya alat ukur. Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah, dan data uji tidak dibuka.

## Percobaan 6E: keragaman model dan ensemble
**Pertanyaan.** Apakah keragaman model (selain Ridge dan RF) atau *ensemble* membuat kurva belajar benar-benar seimbang, yaitu RMSE latih dan validasi berdekatan **pada galat validasi yang lebih rendah** dari Ridge `alpha=1000` (72,83) dan RF `leaf=200` (72,91), pada fitur F1 (29 fitur) yang sama? Kurva yang berdekatan pada galat setara Ridge tidak dihitung berhasil, dan celah lebar tanpa perbaikan validasi berarti menghafal.

**Rancangan.** *Notebook* terpisah `Notebook/Eksplorasi Model dan Ensemble.ipynb` (23 sel, *notebook* utama tidak disunting). Data uji dan berkas tiga stasiun uji tidak dibaca, dan baris sesudah batas data uji dibuang saat pemuatan. F1, `TimeSeriesSplit(5, gap=24)`, imputer median dan *scaler* per *fold* sama dengan Tahap 5. Sel pemeriksa memastikan *naive* 86,82, Ridge 72,83, dan RF 72,91 tereproduksi. Konfigurasi 15 model tunggal ditetapkan di muka (Ridge dan RF acuan, *ExtraTrees* 2, MLP 2, *CatBoost* 2, *kNN* 2, SVR RBF 2 pada contoh 15.000 baris, *Nystroem*+Ridge 2, *Bayesian Ridge*), lalu lima gabungan: E1 rata-rata Ridge+RF, E2 rata-rata Ridge+RF+model tunggal terbaik di luar keduanya (MLP `alpha=30`, **dipilih dari validasi**), E3 rata-rata semua 15 model, E4 rata-rata 8 basis *stacking* (ditetapkan di muka), dan E5 *stacking* dengan meta-model Ridge (`alpha=1`, koefisien tak negatif) yang dilatih hanya pada prediksi *out-of-fold* berurutan di dalam data latih tiap *fold* (`TimeSeriesSplit(3, gap=24)` di dalamnya, imputer dan *scaler* basis dilatih ulang pada bagian latih dalam, `assert` bahwa semua baris meta dan targetnya jatuh sebelum validasi luar). RMSE latih dihitung pada contoh acak tetap 40.000 baris latih per *fold* (sama untuk semua model), sehingga Ridge 66,84 dan RF 58,39 sedikit berbeda dari 66,97 dan 58,56 di *learning curve* Tahap 6. TabPFN tidak diuji (tidak ada di repo dan tidak dipasang).

**Kriteria "seimbang" (ditetapkan sebelum hasil dibaca, usulan):** celah relatif pada 100 persen data tidak lebih dari 0,2 (ambang Aturan 2 di *notebook* utama) **dan** RMSE validasi lebih baik dari Ridge menurut aturan baca yang sama dengan Percobaan 1 sampai 5 (selisih rata-rata positif, melebihi sd selisih berpasangan, membaik di minimal 4 dari 5 *fold*).

| Model | RMSE latih | RMSE validasi | sd antar *fold* | Celah relatif | Selisih vs Ridge (sd selisih) | *Fold* membaik | Aturan baca |
|---|---|---|---|---|---|---|---|
| Ridge (alpha=1000) | 66,84 | 72,83 | 19,38 | 0,08 | acuan | - | - |
| RF (leaf=200) | 58,39 | 72,91 | 19,39 | 0,20 | −0,08 (1,15) | 3 dari 5 | tidak |
| ExtraTrees (leaf=50) | 56,92 | 72,64 | 19,49 | 0,22 | 0,19 (0,60) | 3 dari 5 | tidak |
| ExtraTrees (leaf=200) | 63,98 | 72,70 | 19,47 | 0,12 | 0,13 (1,08) | 4 dari 5 | tidak |
| MLP (alpha=1) | 54,18 | 78,58 | 22,13 | 0,31 | −5,74 (3,21) | 0 dari 5 | tidak |
| MLP (alpha=30) | 66,27 | 72,20 | 19,46 | 0,08 | 0,63 (0,82) | 4 dari 5 | tidak |
| CatBoost (depth=3) | 62,32 | 73,30 | 19,76 | 0,15 | −0,47 (1,70) | 2 dari 5 | tidak |
| CatBoost (depth=6) | 54,53 | 74,02 | 20,05 | 0,26 | −1,18 (2,04) | 1 dari 5 | tidak |
| kNN (k=100) | 48,42 | 77,04 | 21,29 | 0,37 | −4,21 (3,53) | 0 dari 5 | tidak |
| kNN (k=400) | 59,85 | 73,50 | 19,93 | 0,19 | −0,67 (1,48) | 2 dari 5 | tidak |
| SVR RBF (C=0.3) | 57,86 | 76,19 | 23,71 | 0,24 | −3,36 (5,70) | 2 dari 5 | tidak |
| SVR RBF (C=3) | 48,10 | 84,58 | 29,37 | 0,43 | −11,74 (14,36) | 0 dari 5 | tidak |
| Nystroem+Ridge (alpha=100) | 64,32 | 72,94 | 20,17 | 0,12 | −0,11 (1,52) | 3 dari 5 | tidak |
| Nystroem+Ridge (alpha=3000) | 69,67 | 74,92 | 20,41 | 0,07 | −2,08 (2,75) | 1 dari 5 | tidak |
| Bayesian Ridge | 66,83 | 72,93 | 19,39 | 0,08 | −0,10 (0,08) | 0 dari 5 | tidak |
| E1 rata-rata Ridge+RF | 61,85 | 72,00 | 19,38 | 0,14 | 0,83 (0,36) | 5 dari 5 | **ya** |
| E2 rata-rata Ridge+RF+MLP (alpha=30) | 63,20 | 71,86 | 19,31 | 0,12 | 0,98 (0,25) | 5 dari 5 | **ya** |
| E3 rata-rata semua 15 tunggal | 57,76 | 72,20 | 20,01 | 0,20 | 0,64 (0,92) | 3 dari 5 | tidak |
| E4 rata-rata basis stacking (8) | 61,80 | 72,02 | 19,70 | 0,14 | 0,82 (0,58) | 4 dari 5 | **ya** |
| E5 stacking Ridge meta (OOF berurutan) | 63,47 | 72,70 | 20,51 | 0,13 | 0,13 (1,75) | 4 dari 5 | tidak |

Selisih = RMSE Ridge dikurangi RMSE model (positif = lebih baik). Angka dari `Hasil/Tabel/x6e_tabel_model_ringkas.csv` dan `x6e_tabel_per_fold.csv`.

![RMSE validasi dan latih model tunggal dan ensemble](../Hasil/Gambar/x6e_01_rmse_model_ensemble.png)

*Gambar 6E-1. RMSE validasi (batang) dan RMSE latih (lingkaran) menurut model, rata-rata 5 fold. Sumbu horizontal dimulai dari 40, jadi panjang batang tidak sebanding. Data uji dan stasiun uji tidak dibuka.*

**Yang tampak.**
* **Tidak ada model tunggal yang memenuhi aturan baca.** Terbaik MLP `alpha=30` 72,20 (selisih +0,63, sd selisih 0,82, 4 dari 5 *fold*), lalu *ExtraTrees* 72,64 dan 72,70 (selisih +0,19 dan +0,13). SVR, *kNN*, MLP `alpha=1`, dan *CatBoost* `depth=6` memburuk.
* **Model yang lebih lentur melebarkan celah tanpa menurunkan galat validasi**: MLP `alpha=1` celah 0,31 dan RMSE validasi 78,58, *kNN* `k=100` celah 0,37 dan 77,04, SVR `C=3` celah 0,43 dan 84,58, *CatBoost* `depth=6` celah 0,26 dan 74,02. Ini bentuk *overfitting*, bukan kurva seimbang. Sebaliknya, varian yang paling teregularisasi (*Bayesian Ridge*, *Nystroem*+Ridge `alpha=3000`) sama dengan Ridge atau lebih buruk (72,93 dan 74,92).
* **Rata-rata sederhana membaik sedikit.** E1 (Ridge+RF) 72,00, selisih +0,83 (sd selisih 0,36), membaik di 5 dari 5 *fold* (+0,61, +0,36, +0,86, +1,29, +1,05), MAE 53,80 lawan 54,51 pada Ridge. Terhadap RF selisihnya +0,91, dan per *fold* +1,82, +1,70, +0,63, +0,09, +0,32. E4 (basis *stacking* dirata-ratakan) 72,02 (+0,82, 4 dari 5). E2 (menambah MLP) 71,86 (+0,98, 5 dari 5), tetapi MLP dipilih dari validasi, jadi angka E2 optimistis. E3 (rata-rata semua 15, termasuk model buruk) 72,20 tidak memenuhi aturan baca, dan celahnya 0,20.
* ***Stacking* tidak lebih baik daripada rata-rata sederhana.** E5 72,70 (+0,13, sd selisih 1,75). Bobot meta antar *fold* tidak stabil: *fold* 1 menaruh bobot 2,77 pada *Nystroem*+Ridge dengan intersep −180, *fold* 2 hampir seluruhnya pada *ExtraTrees* (1,01) dan RF (0,32), *fold* 4 dan 5 pada Ridge (0,52 dan 0,56) (`x6e_tabel_bobot_stacking.csv`). Dugaan, belum diuji: meta-model dilatih pada prediksi periode lebih awal daripada validasi, dan 3 blok dalam pada *fold* 1 terlalu pendek.

![Learning curve Ridge, RF, MLP, E1, dan E2](../Hasil/Gambar/x6e_02_learning_curve_model_ensemble.png)

*Gambar 6E-2. Learning curve Ridge, RF, MLP `alpha=30`, E1, dan E2 (rata-rata ± sd antar fold, validasi berurutan waktu). Panel kanan bawah menumpuk kurva validasi.*

**Learning curve (tanpa *stacking*).** Pada 100 persen data: Ridge 66,84/72,83 (latih/validasi, celah 0,08), RF 58,39/72,91 (0,20), MLP `alpha=30` 66,27/72,20 (0,08), E1 61,85/72,00 (0,14), E2 63,20/71,86 (0,12). Kurva validasi E1 dan E2 mendatar sejak 50 persen data seperti Ridge dan RF. Aturan 1 tidak terpenuhi pada E1 (penurunan 50 ke 100 persen 1,73 lawan sd selisih 2,14) maupun E2 (2,13 lawan 2,93), jadi data tambahan tidak terbukti masih membantu. Titik 25 persen tidak stabil pada Ridge, E1, dan E2 (RMSE validasi 93,24, 82,38, dan 81,94) dan tidak ditafsirkan.

**Uji kausalitas.** Pemotongan deret dan pengacakan nilai sesudah *T* pada dua stasiun dan tiga *T* acak: 6 dari 6 kasus cocok persis, dan 24 baris target berubah akibat pengacakan (uji ini peka). Prediksi Ridge, RF, dan rata-ratanya pada 21.024 baris validasi *fold* 5 dari deret yang diacak sesudah *T* identik untuk baris sampai *T* (selisih maksimum Ridge 0, RF 8,5e-14 akibat urutan penjumlahan paralel). Pemeriksaan *stacking* berupa `assert` di dalam sel (lolos).

**Penilaian menurut kriteria "seimbang".** E1, E2, dan E4 memenuhi kedua syarat, tetapi besarnya perbaikan 0,8 sampai 1,0 µg/m³ (sekitar 1,1 sampai 1,3 persen dari 72,83) kecil terhadap sd RMSE antar *fold* sekitar 19,4 dan terhadap naive 86,82. Level galat validasi hampir tidak berpindah, jadi kurva menjadi "seimbang" sebagian besar karena rata-rata dua model menurunkan varians prediksi, bukan karena menemukan struktur baru. Ini lebih besar daripada perbaikan Percobaan 1 sampai 5 (maksimum +0,35 pada Ridge), tetapi bukan penurunan galat yang berarti.

* **Kelemahan utama.** (1) Validasi yang sama sudah dipakai berkali-kali di proyek ini, dan percobaan ini membandingkan 19 model dan gabungan dengan Ridge (14 tunggal dan 5 gabungan), jadi risiko seleksi nyata. Uji-*t* berpasangan pada selisih E1 per *fold* memberi p = 0,007 tanpa koreksi, dan sekitar 0,13 bila dikalikan 19 (Bonferroni kasar). Angka ini hanya ilustrasi: lima *fold* berurutan tidak saling bebas dan asumsi uji-*t* tidak terpenuhi. (2) E2 memuat model yang dipilih dari validasi, jadi optimistis. E1 dan E4 ditetapkan di muka, sehingga lebih bersih, tetapi tetap hanya satu rangkaian *fold*. (3) Satu *seed*, RF dan *ExtraTrees* 100 pohon, MLP satu inisialisasi (varians antar inisialisasi tidak diukur, padahal E2 bergantung padanya), SVR hanya pada contoh 15.000 baris, *CatBoost* dan MLP tidak ditala di luar dua nilai yang tertulis. (4) RMSE latih dihitung pada contoh 40.000 baris.
* **Hasil.** Tidak ada model tunggal yang memperbaiki Ridge menurut aturan baca. Rata-rata Ridge+RF memperbaiki RMSE validasi sekitar 0,8 (72,83 menjadi 72,00) dengan celah 0,14, konsisten di 5 dari 5 *fold*, tetapi kecil. *Stacking* berurutan tidak membantu. Keyakinan: tinggi bahwa tidak ada lompatan galat dari keragaman model pada F1 (tidak ada yang mendekati 60-an atau 65), sedang bahwa E1 memang sedikit lebih baik daripada Ridge, rendah bahwa selisihnya bertahan di stasiun uji atau data lain. Catatan sejarah repo: hasil 71,09 (Ridge+RF pada fitur lintas stasiun F3) berasal dari sekitar 85 konfigurasi pada validasi yang sama, memakai F3 yang dibuang penulis, dan tidak diulang di sini. Rata-rata yang setara pada F1 saja memberi 72,00.
* **Konsekuensi.** Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah. Percobaan ini tidak menyarankan mengganti model final: E1 hanya temuan eksplorasi pada validasi, dan memilihnya berdasarkan skor data uji tidak boleh dilakukan. Keputusan memakai E1 pada pelaporan ada pada penulis. Berkas: `Notebook/Eksplorasi Model dan Ensemble.ipynb`, `Hasil/Tabel/x6e_tabel_*.csv`, `Hasil/Gambar/x6e_01_*.png`, `x6e_02_*.png`.

## Percobaan 6C: target, bobot sampel, dan loss
**Pertanyaan.** Tanpa mengubah satu pun kolom F1 (29 fitur), apakah cara memperlakukan **target**, **bobot sampel**, **loss**, atau **cakupan pelatihan** menurunkan RMSE validasi dan membuat kurva belajar seimbang pada galat yang lebih rendah dari Ridge `alpha=1000` (72,83) dan RF beku (72,91)? Pencarian literatur tidak menemukan bukti untuk teknik ini pada PM2.5 24 jam (tidak ditemukan, bukan terbukti gagal), jadi ini uji murni.

**Rancangan.** *Notebook* terpisah `Notebook/Eksplorasi Target dan Bobot.ipynb` (30 sel, dijalankan bersih dari awal, *notebook* utama tidak disunting). Hanya 9 berkas stasiun latih yang dibaca dan baris sesudah batas data uji dibuang saat pemuatan; data uji dan tiga stasiun uji tidak dibuka. F1, `TimeSeriesSplit(5, gap=24)`, imputer median dan *scaler* per *fold* sama dengan Tahap 5, dan `assert` memastikan *naive* 86,82, Ridge 72,83, dan RF 72,91 tereproduksi. Uji kausalitas F1: 36 titik potong, 0 ketidakcocokan. Daftar 24 teknik dikunci di kode sebelum dijalankan:

| Kelompok | Teknik |
|---|---|
| (a) target selisih | a1 terhadap PM2.5 jam *t*, a2 terhadap rata-rata 24 jam, a3 terhadap rata-rata 72 jam, a0 kontrol (S0 pada baris yang sama) |
| (b) transformasi | log1p dan akar kuadrat, masing-masing dengan balik naif dan koreksi *smearing* (Duan), b5 log-rasio terhadap PM2.5 jam *t* |
| (c) bobot sampel | *recency* (setengah-umur 180 dan 365 hari), 1/(PM2.5 jam *t* + median) (c3), 1/(target + median), searah skala, 1/varians target per stasiun |
| (d) loss | Huber (c=1,35 dan 3) dan median pada Ridge lewat IRLS, HGB dengan kerugian mutlak (RF tidak diuji) |
| (e) cakupan | satu model per stasiun, gabungan dengan ID stasiun |
| (f) target ekstrem | *winsorizing* di persentil 99, 99,5, 99,9, pemangkasan di atas persentil 99,5 |

Model: Ridge `alpha=1000` dan RF konfigurasi beku 6.2, tanpa penyetelan. Dua kombinasi (k1 = c3 + per stasiun, k2 = k1 + a1) ditambahkan **setelah** melihat hasil tunggal, jadi pasca-hoc. **Penjagaan kebocoran:** ambang winsor, median bobot, faktor *smearing*, dan skala Huber dihitung hanya dari data latih tiap *fold* di dalam satu fungsi yang tidak menerima target validasi, dan diuji dengan menyembunyikan seluruh target validasi lalu menjalankan ulang semua teknik Ridge: 0 dari 135 prediksi berubah. Aturan baca sama dengan Percobaan 1 sampai 5 (selisih rata-rata positif, melebihi sd selisih berpasangan, membaik di minimal 4 dari 5 *fold*).

**Kelemahan dulu.** (1) Validasi yang sama sudah dipakai berkali-kali, dan 50 perbandingan di sini menaikkan peluang selisih positif karena kebetulan. (2) k1 dan k2 dipilih setelah melihat skor. (3) `alpha` dan konfigurasi RF dipilih untuk S0 dan tidak ditala ulang untuk teknik lain; konstanta bobot dan skala Huber tidak divariasikan. (4) Satu *seed* RF. (5) HGB untuk uji loss adalah model berbeda dengan hiperparameter terkunci yang belum disetel. (6) Per stasiun dan ID stasiun tidak dapat dipakai untuk stasiun yang belum pernah dilihat (3 stasiun uji).

**Hasil** (RMSE validasi rata-rata 5 *fold*; penurunan terhadap S0 positif = lebih baik; sd RMSE antar *fold* sekitar 19). Dari 50 perbandingan (Ridge 26, RF 23, HGB 1), **13 selisihnya positif dan tidak satu pun memenuhi aturan baca**.

| Teknik | Ridge | Penurunan (sd selisih, *fold* membaik) | RF | Penurunan (sd selisih, *fold* membaik) |
|---|---|---|---|---|
| S0 (acuan) | 72,83 | acuan | 72,91 | acuan |
| a1 selisih terhadap PM2.5 jam *t* | 72,79 | +0,04 (0,10; 3 dari 5) | 72,92 | 0,00 (0,71; 2 dari 5) |
| a2 selisih terhadap rata-rata 24 jam | 73,58 | −0,75 (0,71; 0 dari 5) | 74,92 | −2,01 (2,97; 1 dari 5) |
| b1 log1p, balik naif | 78,97 | −6,14 (4,92; 1 dari 5) | 79,01 | −6,10 (4,90; 0 dari 5) |
| b2 log1p, *smearing* | 77,29 | −4,46 (2,49; 0 dari 5) | 75,65 | −2,74 (3,66; 0 dari 5) |
| b4 akar kuadrat, *smearing* | 74,14 | −1,30 (0,87; 0 dari 5) | 74,06 | −1,14 (1,88; 1 dari 5) |
| c2 *recency* 365 hari | 72,99 | −0,15 (0,28; 2 dari 5) | 72,90 | +0,02 (0,36; 3 dari 5) |
| **c3 bobot 1/(PM2.5 jam *t* + median)** | 72,35 | **+0,49** (0,72; 3 dari 5) | 72,55 | **+0,37** (0,64; 3 dari 5) |
| c4 bobot 1/(target + median) | 78,20 | −5,37 (4,60; 0 dari 5) | 77,21 | −4,29 (4,07; 0 dari 5) |
| d1 Huber c=1,35 | 73,26 | −0,43 (1,18; 2 dari 5) | tidak diuji | |
| d3 median | 72,86 | −0,03 (1,56; 2 dari 5) | tidak diuji | |
| e1 per stasiun | 72,66 | +0,18 (0,26; 3 dari 5) | 72,60 | +0,31 (1,84; 2 dari 5) |
| e2 ID stasiun | 72,85 | −0,02 (0,03; 2 dari 5) | 72,99 | −0,08 (0,23; 2 dari 5) |
| f3 *winsor* persentil 99,9 | 72,83 | +0,01 (0,01; 4 dari 5) | 72,80 | +0,12 (0,18; 4 dari 5) |
| f4 pangkas di atas persentil 99,5 | 73,09 | −0,26 (0,46; 1 dari 5) | 73,28 | −0,37 (1,14; 3 dari 5) |
| k1 c3 + per stasiun (pasca-hoc) | 72,22 | +0,62 (0,75; 3 dari 5) | 72,71 | +0,20 (1,89; 2 dari 5) |
| k2 k1 + a1 (pasca-hoc) | 72,31 | +0,53 (0,67; 4 dari 5) | 75,60 | −2,69 (2,70; 1 dari 5) |

Baris lain (a3, a0, b3, b5, c1, c5, c6, d2, f1, f2) ada di `Hasil/Tabel/x6c_tabel_target_bobot_loss_ringkas.csv`. HGB dengan kerugian mutlak 76,44 lawan 75,45 untuk HGB kuadrat (−0,99; sd selisih 2,92; 3 dari 5 *fold*).

![Selisih RMSE validasi tiap teknik terhadap S0](../Hasil/Gambar/x6c_01_selisih_rmse_per_teknik.png)

*Gambar 6C-1. Penurunan RMSE validasi tiap teknik terhadap S0 pada Ridge dan RF (batang galat = sd selisih antar fold). Biru = positif.*

**Mengapa log1p dan akar kuadrat memburuk** (diagnosis di *notebook*, 6C.8; keyakinan sedang). Balik naif menurunkan rata-rata prediksi (bias −24,5 pada log1p dan −11,1 pada akar kuadrat di Ridge). *Smearing* mengembalikan bias rata-rata (+1,53 dan +1,31), tetapi RMSE tetap lebih buruk dari S0 (77,29 dan 74,14). Pengelompokan menurut PM2.5 jam *t* menunjukkan bias bersyarat tidak hilang: dengan *smearing* kelompok 0 sampai 35 diprediksi terlalu tinggi (+15,6; S0 +11,0) dan kelompok di atas 150 terlalu rendah (−27,4; S0 −10,6), dan RMSE kelompok di atas 150 (yang menentukan RMSE) naik dari 122,8 menjadi 128,2. Satu faktor koreksi tunggal tidak bisa memperbaiki bias yang berbeda di tiap tingkat polusi. Kode percobaan lama 05.5 tidak dibuka ulang, jadi tidak dapat dipastikan penyebabnya sama di sana. Satu-satunya perlakuan yang positif di kedua model, bobot c3, memperbaiki kelompok 0 sampai 35 (RMSE 44,3 lawan 45,9; bias +8,3 lawan +11,0) dan tidak mengubah kelompok di atas 150 (122,8), sehingga bersihnya hanya sekitar 0,4 sampai 0,5.

**Kurva belajar** (model beku, 5 *fold*; S0 mereproduksi kurva 6.1):

| Model | Teknik | RMSE latih | RMSE validasi | Celah relatif | Aturan 1 (data tambahan membantu) |
|---|---|---|---|---|---|
| Ridge | S0 | 66,97 | 72,83 | 0,08 | tidak |
| Ridge | c3 | 67,20 | 72,35 | 0,07 | tidak |
| Ridge | k1 | 67,18 | 72,22 | 0,07 | tidak |
| RF | S0 | 58,56 | 72,91 | 0,197 | tidak |
| RF | c3 | 60,86 | 72,55 | 0,16 | tidak |
| RF | k1 | 67,32 | 72,71 | 0,07 | tidak |

![Learning curve S0, c3, dan k1](../Hasil/Gambar/x6c_02_learning_curve_bobot_dan_stasiun.png)

*Gambar 6C-2. Learning curve S0 dibanding bobot c3 dan kombinasi pasca-hoc k1 (RMSE latih putus-putus dan validasi, rata-rata 5 fold, data uji tidak dibuka).*

Yang tampak pada Gambar 6C-2: kurva validasi ketiganya berimpit dari 50 persen data ke atas dan mendatar pada sekitar 72 sampai 73. Kurva Ridge sudah berdekatan sejak S0 (celah 0,08), jadi tidak ada yang diperbaiki di sana. Pada RF, k1 menyempitkan celah (0,197 menjadi 0,074) **dengan menaikkan RMSE latih** (58,56 menjadi 67,32), bukan dengan menurunkan RMSE validasi (72,91 menjadi 72,71): kurva lebih berdekatan karena model per stasiun lebih tidak lentur, dan model itu tidak dapat dipakai untuk stasiun yang belum pernah dilihat. Pada data kecil, Ridge k1 lebih tenang (RMSE validasi 77,14 dan 77,36 pada 10 dan 25 persen data lawan 85,11 dan 93,24 pada S0), tetapi selisihnya mengecil menjadi 2,9 pada 75 persen data (76,45 lawan 73,55) dan 0,6 pada 100 persen.

* **Kesimpulan 6C:** tidak ada perlakuan target, bobot sampel, loss, atau cakupan pelatihan yang menurunkan RMSE validasi secara berarti dan memenuhi aturan baca. Selisih positif terbesar (k1 Ridge +0,62, c3 Ridge +0,49) berada di bawah sd selisihnya dan jauh di bawah sd RMSE antar *fold* (sekitar 19). Keyakinan tinggi bahwa tidak ada perbaikan besar (di atas 1 µg/m³), sedang untuk efek kecil di bawah 1 µg/m³. Hasil ini searah dengan bagian 6D (galat 24 jam sebagian besar terbatas informasi, bukan perlakuan target).
* **Kurva "seimbang pada galat lebih rendah" tidak tercapai.** Yang tercapai hanya kurva yang lebih berdekatan pada galat yang sama (RF per stasiun), dengan harga tidak berlaku untuk stasiun baru.
* Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah.

## 7. Ringkasan perbandingan
Selisih RMSE validasi terhadap S0 (T0 pada Percobaan 3, nilainya sama dengan S0), dihitung sebagai RMSE S0 dikurangi RMSE himpunan. Tanda positif berarti membaik, negatif berarti memburuk. Angka disalin dari `Hasil/Tabel/x1_tabel_lag_rolling_ringkas.csv`, `x2_tabel_siklik_kalender_ringkas.csv`, `xd_tabel_temp_dewp_ringkas.csv`, `x_musim_tabel_ringkas.csv`, dan `xn_tabel_tetangga_ringkas.csv` (Ridge `alpha=1000`, RF konfigurasi beku 6.2, seed 42, rata-rata 5 *fold*, `gap=24`).

| Percobaan | Himpunan | Selisih Ridge | *Fold* membaik (Ridge) | Selisih RF | *Fold* membaik (RF) |
|---|---|---|---|---|---|
| 1 *lag* dan *rolling* | S1 | −0,266 | 2 dari 5 | **+0,098** | 3 dari 5 |
| 1 | S2 | −0,867 | 1 dari 5 | −0,401 | 2 dari 5 |
| 1 | S3 | −1,439 | 1 dari 5 | −0,145 | 3 dari 5 |
| 2 siklik dan kalender | K1 | −0,231 | 0 dari 5 | −1,338 | 1 dari 5 |
| 2 | K2 | −0,378 | 3 dari 5 | −0,195 | 3 dari 5 |
| 2 | K3 | −0,645 | 3 dari 5 | −1,364 | 1 dari 5 |
| 3 TEMP dikurangi DEWP | T1 | −0,001 | 2 dari 5 | −0,097 | 2 dari 5 |
| 4 interaksi musim | M1 | −0,262 | 2 dari 5 | −0,174 | 0 dari 5 |
| 4 | M2 | −0,672 | 1 dari 5 | −0,385 | 0 dari 5 |
| 4 | M3 | −0,255 | 2 dari 5 | −0,225 | 1 dari 5 |
| 4 | M4 | −0,640 | 1 dari 5 | −0,386 | 0 dari 5 |
| 4 model terpisah per musim | P | −0,782 | 1 dari 5 | −1,068 | 1 dari 5 |
| 5 fitur stasiun tetangga | N1 | **+0,349** | 5 dari 5 | −0,031 | 3 dari 5 |
| 5 | N2 | +0,115 | 5 dari 5 | −0,168 | 1 dari 5 |
| 5 | N3 | **+0,128** | 5 dari 5 | **+0,023** | 3 dari 5 |

Dari 30 sel perbandingan, lima yang positif: RF pada S1 (+0,098, di bawah sd selisihnya 0,453) dan empat dari Percobaan 5 (Ridge N1 +0,349, N2 +0,115, N3 +0,128, dan RF N3 +0,023). Dari semuanya hanya Ridge N1 dan N3 yang memenuhi aturan baca, dan besarnya 0,35 dan 0,13 µg/m³. Selisih negatif terbesar adalah −1,439 (Ridge S3). Seluruh selisih, positif maupun negatif, jauh di bawah sd RMSE antar *fold* yang sekitar 19. Pada K2 Ridge, tiga dari lima *fold* membaik tetapi rata-rata tetap memburuk karena *fold* 1 memburuk 2,01.

Catatan tentang dua aturan yang berbeda. Aturan baca perbaikan RMSE (rata-rata selisih positif, melebihi sd selisih berpasangan, dan membaik di minimal 4 dari 5 *fold*) tidak terpenuhi oleh himpunan mana pun pada Percobaan 1 sampai 4, dan hanya terpenuhi oleh Ridge N1 dan N3 pada Percobaan 5. Itu berbeda dari Aturan 1 pada tabel *learning curve* ("data tambahan membantu", yaitu penurunan RMSE validasi dari 50 ke 100 persen data melebihi sd selisihnya). Aturan 1 tercatat terpenuhi pada S1 dan S3 (Ridge dan RF), RF K2, dan Ridge M4, tetapi pada semuanya RMSE validasi akhir tidak lebih baik daripada S0 (kecuali RF S1 yang selisihnya +0,098, di bawah sd). Jadi aturan itu menandai bahwa kurva masih turun di ujung, bukan bahwa fitur baru memperbaiki *underfitting*.

## 8. Kesimpulan
* **Tidak terbukti membantu secara berarti, pada kelima percobaan.** Percobaan 1: selisih terbesar terhadap S0 adalah 1,44 (Ridge S3, memburuk), dan satu-satunya selisih yang membaik adalah RF pada S1 (+0,10), di bawah sd selisihnya (0,45). Percobaan 2: semua selisih negatif (terbesar 1,36, RF K3). Percobaan 3: Ridge 0,00 dan RF −0,10 (derau *seed* RF membalik tandanya). Percobaan 4: semua selisih negatif (antara −0,17 dan −1,07), termasuk di musim dingin. Percobaan 5 (fitur stasiun tetangga): hanya Ridge yang membaik, terbesar +0,35 pada rata-rata 8 tetangga (N1) dan +0,13 pada N3, keduanya memenuhi aturan baca secara teknis, sedangkan RF tidak membaik (−0,17 sampai +0,02). Seluruh selisih jauh lebih kecil daripada sd RMSE antar *fold* yang sekitar 19. Keyakinan tinggi bahwa tidak ada perbaikan besar, dan sedang bahwa tidak ada efek kecil di bawah 1 µg/m³, karena lima *fold* tidak cukup untuk menolaknya. Perbaikan 0,35 pada Percobaan 5 sebanding dengan selisih akibat memilih `alpha` Ridge lain (0,31) dan tidak sebanding dengan harga yang dibayar: model N1, N2, N3 membutuhkan PM2.5 stasiun lain saat inferensi, sehingga makna uji di stasiun lain berubah (lihat bagian 6).
* **Dugaan, belum terbukti:** hasil ini sejalan dengan batas informasi fitur pada horizon 24 jam, tetapi percobaan ini tidak membuktikan penyebabnya. Pada RF, pelebaran celah paling besar muncul pada himpunan yang memuat `hari_tahun_sin/cos` (K1 dan K3), dan tidak pada kalender saja (K2). Dugaan bahwa fitur hari dalam tahun memudahkan penghafalan episode di periode latih belum diuji terpisah.
* **Keterbatasan:** validasi yang sama sudah dipakai berkali-kali, hiperparameter RF tidak ditala ulang untuk fitur yang lebih banyak, dan hanya satu *seed*. Pada Percobaan 2, hanya tiga kejadian Tahun Baru Imlek ada di data latih, dan kalender hari target (t+24) tidak diuji karena aturan "hanya informasi sampai jam *t*".
* **Belum diuji:** kalender hari target (t+24) dan `hari_tahun` saja. *Gradient boosting* yang disetel sudah diuji di Percobaan 6A (tidak membaik). TEMP dikurangi DEWP sudah diuji di Percobaan 3. Interaksi musim sudah diuji di Percobaan 4 (hanya dengan `PM2.5`, `TEMP`, `WSPM`, dan batas musim kalender). Fitur stasiun tetangga sudah diuji di Percobaan 5 (hanya PM2.5 tetangga, dan hanya di 9 stasiun latih, belum di stasiun uji).
* **Status:** semua percobaan ini eksplorasi pada validasi berurutan, bukan hasil final. Data uji tidak dibuka dan tidak dipakai untuk memilih apa pun. Karena validasi yang sama sudah dipakai berkali-kali, selisih kecil tidak boleh dibaca sebagai bukti. Penyebab pasti *underfitting* (dugaan batas informasi fitur pada horizon 24 jam) belum terbukti.
* **Belum diuji:** kalender hari target (t+24), `hari_tahun` saja, dan *gradient boosting* yang disetel. TEMP dikurangi DEWP sudah diuji di Percobaan 3. Interaksi musim sudah diuji di Percobaan 4 (hanya dengan `PM2.5`, `TEMP`, `WSPM`, dan batas musim kalender). Fitur stasiun tetangga sudah diuji di Percobaan 5 (hanya PM2.5 tetangga, dan hanya di 9 stasiun latih, belum di stasiun uji).
* **Status:** semua percobaan ini eksplorasi pada validasi berurutan, bukan hasil final. Data uji tidak dibuka dan tidak dipakai untuk memilih apa pun. Karena validasi yang sama sudah dipakai berkali-kali, selisih kecil tidak boleh dibaca sebagai bukti. Penyebab pasti *underfitting* (dugaan batas informasi fitur pada horizon 24 jam) belum terbukti, meskipun bagian 6D memberi dukungan yang searah.
* **Diagnosis per horizon dan batas atas (bagian 6D):** *skill* model turun dari 0,94 (h=1) ke 0,20 (h=24) dan 0,05 (h=48), dan kurva mendatar di semua horizon termasuk yang sehat, jadi "mendatar" saja bukan bukti *underfitting*. Cuaca aktual pada jam target (bocor secara desain, hanya alat ukur) menurunkan RMSE h=24 dari 72,83 ke 60,36 (Ridge) dan dari 72,91 ke 61,51 (RF), sedangkan model lebih lentur dengan F1 saja tidak membantu. Dugaan batas informasi pada 24 jam kini **didukung** oleh empat bukti yang searah (keyakinan sedang sampai tinggi), tetapi bukan bukti pasti: konfigurasi tidak disetel per horizon dan hanya tiga keluarga model.
* **Perlakuan target, bobot, dan loss (bagian 6C):** dari 50 perbandingan pada Ridge, RF beku, dan HGB, 13 selisihnya positif (terbesar +0,62, pasca-hoc, dan +0,49 untuk bobot 1/(PM2.5 jam *t* + median)) dan tidak ada yang memenuhi aturan baca. Transformasi log1p dan akar kuadrat memburuk (−1,14 sampai −6,14) walaupun bias rata-rata dikoreksi dengan *smearing*, karena bias bersyarat di tingkat PM2.5 tinggi tidak hilang. Kurva yang lebih berdekatan (RF per stasiun) dicapai dengan menaikkan RMSE latih, bukan menurunkan RMSE validasi.
* Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah.
