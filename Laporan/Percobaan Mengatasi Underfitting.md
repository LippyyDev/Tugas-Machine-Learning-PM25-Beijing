# Percobaan Mengatasi *Underfitting*

Ringkasan eksplorasi pasca-tahap 6. Semua angka disalin dari versi lengkap catatan ini (ada di riwayat git sebelum commit pemendekan) dan dari keluaran *notebook* masing-masing; tidak ada angka baru. Ini eksplorasi di validasi berurutan (5 *fold*, `gap=24`, fitur F1 29 kolom, Ridge `alpha=1000` dan RF konfigurasi beku 6.2), bukan hasil final. Data uji dan ketiga stasiun uji tidak dibuka.

## 1. Latar
*Learning curve* Ridge dan RF mendatar sejak sekitar 50 persen data latih pada RMSE validasi 72,83 (Ridge) dan 72,91 (RF), jauh di atas RMSE latih dan di bawah *naive* (86,82). Pembacaan awal menyebutnya cenderung *underfitting* atau keterbatasan informasi fitur pada horizon 24 jam. Percobaan di bawah menguji apakah kurva bisa dibuat turun atau lebih seimbang pada galat yang lebih rendah. Acuannya S0 (Ridge 72,83, RF 72,91).

![Learning curve Ridge dan random forest pada fitur awal (S0)](../Hasil/Gambar/t6_02_learning_curve.png)

*Gambar 1. Learning curve fitur awal (S0), rata-rata dan sd antar fold. Pita sd lebar dan saling menutupi, sehingga selisih kecil antar titik tidak bisa dibaca sebagai perbedaan.*

## 2. Ringkasan per percobaan
"Lolos aturan baca" berarti selisih rata-rata RMSE terhadap S0 positif, lebih besar daripada sd selisih berpasangan, dan membaik di minimal 4 dari 5 *fold*. Sd RMSE antar *fold* sendiri sekitar 19.

| Percobaan | Yang diuji | RMSE validasi (S0: Ridge 72,83, RF 72,91) | Lolos aturan baca |
|---|---|---|---|
| 1 | Fitur *lag* dan *rolling* tambahan PM2.5 dan ko-polutan (S1 sampai S3) | Ridge 73,10 sampai 74,27; RF 72,81 sampai 73,31 | Tidak |
| 2 | Siklik tambahan dan kalender (K1 sampai K3) | Ridge 73,06 sampai 73,48; RF 73,11 sampai 74,28 | Tidak |
| 3 | `TEMP` dikurangi `DEWP` (T1) | Ridge 72,83; RF 73,01 | Tidak |
| 4 | Interaksi musim dan model terpisah per musim (M1 sampai M4, P) | Ridge 73,09 sampai 73,62; RF 73,09 sampai 73,98 | Tidak |
| 5 | PM2.5 stasiun tetangga (N1 sampai N3) | Ridge 72,48 sampai 72,72; RF 72,89 sampai 73,08 | Hanya Ridge N1 (+0,35) dan N3 (+0,13), secara teknis |
| 6A | *Gradient boosting* tertala (LightGBM, XGBoost, HGB), validasi bersarang | Konfigurasi LightGBM terpilih 72,89; pemilihan bersarang 74,00 sampai 74,41 | Tidak |
| 6B | Jaringan saraf | Belum masuk ke catatan ini (sedang dikerjakan di thread lain), diisi nanti | Belum ada |
| 6C | Target, bobot sampel, dan loss (24 teknik, 50 perbandingan) | Terbaik c3 Ridge 72,35 dan RF 72,55; k1 pasca-hoc Ridge 72,22; log1p memburuk ke sekitar 79 | Tidak (13 selisih positif, 0 lolos) |
| 6D | Diagnosis per horizon dan batas atas cuaca t+h (bukan upaya menurunkan RMSE) | Lihat bagian 3 | Tidak berlaku |
| 6E | Keragaman model dan *ensemble* | Tunggal terbaik MLP 72,20 (tidak lolos); E1 rata-rata Ridge+RF 72,00; E2 +MLP 71,86 | Ya untuk E1, E2, E4 (+0,8 sampai +1,0); tidak untuk semua model tunggal dan *stacking* |

**Satu atau dua kalimat per percobaan.**
* **1 sampai 4.** Semua selisih terhadap S0 negatif kecuali RF pada S1 (+0,10, di bawah sd selisihnya 0,45). Fitur tambahan menurunkan RMSE latih, bukan RMSE validasi, sehingga celah melebar, dan kurva validasi tetap mendatar sejak sekitar 50 persen data (Gambar 2). F1 sudah memuat siklik jam, hari dalam pekan, dan bulan, jadi Percobaan 2 hanya menguji tambahannya.
* **5.** Hanya Ridge yang membaik kecil (N1 +0,35, N3 +0,13), sebanding dengan selisih akibat memilih `alpha` lain (0,31), dan rata-rata tetangga berkorelasi 0,937 dengan PM2.5 stasiun sendiri. Fitur ini butuh PM2.5 stasiun lain saat inferensi, sehingga makna "stasiun uji tidak terlihat" berubah, dan itu tidak diuji di stasiun uji.
* **6A.** Menaikkan kapasitas hanya menurunkan galat latih (66,97 menjadi 60,37) tanpa menurunkan galat validasi, jadi celah melebar. Pemilihan bersarang justru lebih buruk daripada Ridge, kemungkinan karena validasi dalam berisik (dugaan, belum diuji terpisah).
* **6C.** Log1p dan akar kuadrat memburuk walau bias rata-rata dikoreksi (*smearing*), karena bias bersyarat di PM2.5 tinggi tidak hilang. RF per stasiun menyempitkan celah hanya dengan menaikkan RMSE latih, dan tidak berlaku untuk stasiun baru.
* **6E.** Model yang lebih lentur melebarkan celah tanpa menurunkan galat validasi (celah 0,26 sampai 0,43, RMSE validasi 74 sampai 85). Rata-rata Ridge+RF membaik 0,83 di 5 dari 5 *fold*, sedangkan *stacking* berurutan tidak membantu (72,70, bobot meta tidak stabil).

![Learning curve S0, S1, dan S3 pada Ridge dan random forest](../Hasil/Gambar/x1_02_learning_curve_lag_rolling.png)

*Gambar 2. Learning curve S0 dibanding S1 dan S3 (Percobaan 1). Kurva validasi berimpit dan mendatar, kurva latih S3 turun sehingga celah melebar (Ridge 5,86 menjadi 8,73; RF 14,35 menjadi 17,23).*

## 3. Diagnosis per horizon dan batas atas (6D)
Pertanyaannya: apakah kurva 24 jam mendatar karena model kurang lentur atau karena informasinya tidak cukup. Dengan konfigurasi beku untuk semua horizon (tidak disetel ulang per horizon), *skill* model, yaitu fraksi varians yang dijelaskan dibanding tebakan konstan, turun mulus: 0,94 (h=1), 0,20 (h=24), dan 0,05 (h=48) pada Ridge. Kurva juga mendatar di semua horizon termasuk h=1 yang sehat, jadi "mendatar" saja bukan bukti *underfitting*.

![Learning curve Ridge dan RF per horizon](../Hasil/Gambar/x6d_02_learning_curve_per_horizon.png)

*Gambar 3. Learning curve per horizon (rata-rata dan sd antar fold, gap sama dengan horizon).*

Sebagai batas atas diagnostik, cuaca aktual pada jam target t+24 ditambahkan ke F1. Itu **bocor secara desain**: nilainya tidak ada saat prediksi dibuat, jadi hanya alat ukur dan tidak boleh dilaporkan sebagai kinerja model. RMSE h=24 turun dari 72,83 ke 60,36 (Ridge) dan dari 72,91 ke 61,51 (RF), sekitar 59 sampai 62 pada ketiga keluarga model, hampir seluruhnya dari `TEMP`, `DEWP`, `PRES`. Penurunan itu tumbuh dengan horizon (0,09 di h=1, 12,47 di h=24, 14,85 di h=48 pada Ridge). Angka ini optimistis, karena prakiraan nyata punya galat sendiri dan seberapa besar tidak diuji.

![Batas atas cuaca aktual pada h=24 dan learning curve dengan cuaca](../Hasil/Gambar/x6d_03_batas_atas_cuaca.png)

*Gambar 4. Kiri: RMSE validasi h=24 dengan cuaca aktual t+24 (bocor, bukan model). Kanan: learning curve h=24 tanpa dan dengan cuaca aktual.*

## 4. Kesimpulan
* **Tidak ada percobaan yang memperbaiki RMSE secara bermakna.** Yang lolos aturan baca hanya Ridge N1 dan N3 (+0,35 dan +0,13, Percobaan 5) dan gabungan E1, E2, E4 (+0,8 sampai +1,0, Percobaan 6E). Semuanya kecil dibanding sd RMSE antar *fold* sekitar 19. Keyakinan tinggi bahwa tidak ada perbaikan besar (di atas 1 µg/m³), sedang untuk efek kecil di bawah 1 µg/m³.
* **Dugaan batas informasi pada 24 jam, belum terbukti.** Percobaan 6D, 6A, dan 6E searah: model yang lebih lentur dengan F1 tidak membantu, celah Ridge kecil (5,86) sehingga bukan *overfitting*, dan cuaca aktual t+24 (diagnostik, bocor) menurunkan RMSE ke sekitar 60. Keyakinan sedang sampai tinggi, bukan bukti pasti: konfigurasi tidak disetel per horizon dan hanya tiga keluarga model yang dicoba.
* **Rata-rata Ridge+RF (E1) hanya sekitar 1 persen dan optimistis.** RMSE 72,00 lawan 72,83, dengan celah 0,14. E2 memuat MLP yang dipilih dari validasi, dan 6E membandingkan 19 model dan gabungan pada validasi yang sama. Keyakinan rendah bahwa selisihnya bertahan di stasiun uji. E1 tidak disarankan sebagai pengganti model final.
* **Kelemahan yang perlu diingat.** (1) Validasi yang sama dipakai berkali-kali, dan risiko seleksi nyata (50 perbandingan di 6C, 19 di 6E, dua kombinasi 6C dipilih sesudah melihat hasil). (2) F1 sudah memuat siklik, sehingga Percobaan 2 hanya menguji tambahan. (3) Fitur tetangga mengubah makna stasiun uji tidak terlihat. (4) Hiperparameter tidak ditala ulang untuk fitur atau teknik baru, dan umumnya hanya satu *seed*.
* **Status.** Semua ini eksplorasi di validasi, bukan hasil final, dan data uji tidak dibuka dan tidak dipakai memilih apa pun. Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah.

Gambar lain dari percobaan ini tetap tersimpan di `Hasil/Gambar/` dan tabel lengkap di `Hasil/Tabel/`, tetapi tidak disematkan di sini.
