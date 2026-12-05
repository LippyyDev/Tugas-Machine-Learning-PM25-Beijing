# Percobaan Mengatasi *Underfitting*

Catatan singkat eksplorasi pasca-tahap 6. Semua angka berasal dari keluaran *notebook* (Percobaan 1: sel 87 sampai 95, commit `fcaa9ad` dan `3fc1f07`; Percobaan 2: sel 96 sampai 103). Ini eksplorasi, bukan hasil final. Data uji tidak dibuka.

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

## 4. Kesimpulan
* **Tidak terbukti membantu, pada kedua percobaan.** Percobaan 1: selisih terbesar terhadap S0 adalah 1,44 (Ridge S3, memburuk), dan satu-satunya selisih yang membaik adalah RF pada S1 (+0,10), di bawah sd selisihnya (0,45). Percobaan 2: semua selisih negatif (terbesar 1,36, RF K3). Seluruh selisih jauh lebih kecil daripada sd RMSE antar *fold* yang sekitar 19. Keyakinan tinggi bahwa tidak ada perbaikan besar, dan sedang bahwa tidak ada efek kecil di bawah 1 µg/m³, karena lima *fold* tidak cukup untuk menolaknya.
* **Dugaan, belum terbukti:** hasil ini sejalan dengan batas informasi fitur pada horizon 24 jam, tetapi percobaan ini tidak membuktikan penyebabnya. Pada RF, pelebaran celah paling besar muncul pada himpunan yang memuat `hari_tahun_sin/cos` (K1 dan K3), dan tidak pada kalender saja (K2). Dugaan bahwa fitur hari dalam tahun memudahkan penghafalan episode di periode latih belum diuji terpisah.
* **Keterbatasan:** validasi yang sama sudah dipakai berkali-kali, hiperparameter RF tidak ditala ulang untuk fitur yang lebih banyak, dan hanya satu *seed*. Pada Percobaan 2, hanya tiga kejadian Tahun Baru Imlek ada di data latih, dan kalender hari target (t+24) tidak diuji karena aturan "hanya informasi sampai jam *t*".
* **Belum diuji:** TEMP dikurangi DEWP, kalender hari target (t+24), `hari_tahun` saja, dan *gradient boosting* yang disetel.
* Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah.
