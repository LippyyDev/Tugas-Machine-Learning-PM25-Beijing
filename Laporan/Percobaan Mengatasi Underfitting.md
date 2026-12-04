# Percobaan Mengatasi *Underfitting*

Catatan singkat eksplorasi pasca-tahap 6. Semua angka berasal dari keluaran *notebook* (sel 87 sampai 95, commit `fcaa9ad` dan `3fc1f07`). Ini eksplorasi, bukan hasil final. Data uji tidak dibuka.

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

## 3. Kesimpulan
* **Tidak terbukti membantu.** Selisih terbesar terhadap S0 adalah 1,44 (Ridge S3, memburuk), jauh lebih kecil daripada sd RMSE antar *fold* yang sekitar 19. Satu-satunya selisih yang membaik adalah RF pada S1 (+0,10), dan itu di bawah sd selisihnya (0,45).
* **Dugaan, belum terbukti:** hasil ini sejalan dengan batas informasi fitur pada horizon 24 jam, tetapi percobaan ini tidak membuktikan penyebabnya.
* **Keterbatasan:** validasi yang sama sudah dipakai berkali-kali, hiperparameter RF tidak ditala ulang untuk fitur yang lebih banyak, dan hanya satu *seed*.
* **Belum diuji:** fitur siklik, TEMP dikurangi DEWP, dan *gradient boosting* yang disetel.
* Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah.
