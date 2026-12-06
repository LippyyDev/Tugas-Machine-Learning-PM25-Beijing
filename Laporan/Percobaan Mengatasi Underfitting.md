# Percobaan Mengatasi *Underfitting*

Enam kelompok cara dicoba untuk menurunkan galat prediksi PM2.5 24 jam ke depan: fitur tambahan, fitur stasiun tetangga, model yang lebih lentur, perlakuan target, gabungan model, dan diagnosis per horizon. Tidak satu pun menurunkan RMSE secara bermakna. Perbaikan terbaik hanya sekitar 0,8 dari 72,83, jauh di bawah simpangan baku RMSE antar *fold* yang sekitar 19. Dugaannya, galat itu berasal dari terbatasnya informasi pada fitur, bukan dari model yang kurang kuat. Ini belum terbukti.

Semua angka disalin dari versi lengkap catatan ini (riwayat git) dan dari keluaran *notebook* masing-masing, tanpa angka baru. Percobaan dijalankan pada validasi berurutan (5 *fold*, `gap=24`, fitur F1 29 kolom, Ridge `alpha=1000`, RF konfigurasi beku 6.2) dan bukan hasil final. Data uji dan tiga stasiun uji tidak dibuka.

## 1. Latar dan aturan baca
*Learning curve* adalah grafik galat model terhadap jumlah data latih. Pada fitur awal (S0), kurva validasi Ridge dan RF mendatar sejak sekitar 50 persen data di RMSE 72,83 dan 72,91. Angka itu jauh di atas RMSE latih, tetapi di bawah model *naive* (86,82). Kurva datar setinggi ini bisa berarti *underfitting* atau keterbatasan informasi untuk horizon 24 jam. Suatu perbaikan dianggap lolos "aturan baca" bila selisih rata-rata RMSE terhadap S0 positif, lebih besar daripada sd selisih berpasangan, dan membaik di minimal 4 dari 5 *fold*.

## 2. Ringkasan percobaan
| Percobaan | Yang diuji | RMSE validasi (S0: Ridge 72,83, RF 72,91) | Lolos aturan baca |
|---|---|---|---|
| 1 | *Lag* dan *rolling* tambahan (S1 sampai S3) | Ridge 73,10 sampai 74,27; RF 72,81 sampai 73,31 | Tidak |
| 2 | Siklik tambahan dan kalender (K1 sampai K3) | Ridge 73,06 sampai 73,48; RF 73,11 sampai 74,28 | Tidak |
| 3 | `TEMP` dikurangi `DEWP` (T1) | Ridge 72,83; RF 73,01 | Tidak |
| 4 | Interaksi musim dan model per musim (M1 sampai M4, P) | Ridge 73,09 sampai 73,62; RF 73,09 sampai 73,98 | Tidak |
| 5 | PM2.5 stasiun tetangga (N1 sampai N3) | Ridge 72,48 sampai 72,72; RF 72,89 sampai 73,08 | Ridge N1 dan N3 saja (+0,35 dan +0,13) |
| 6A | *Gradient boosting* tertala, validasi bersarang | LightGBM terpilih 72,89; pemilihan bersarang 74,00 sampai 74,41 | Tidak |
| 6B | Jaringan saraf: MLP, GRU, TCN, MLP horizon bantu | MLP 72,66 sampai 75,45; GRU 74,82 sampai 76,04; TCN 79,47 sampai 84,17; MLP horizon bantu 72,11 sampai 73,07 | Hanya MLP horizon bantu (+0,6 sampai +0,7) |
| 6C | Target, bobot sampel, *loss* (24 teknik, 50 perbandingan) | Terbaik c3 Ridge 72,35 dan RF 72,55; k1 pasca-hoc Ridge 72,22; log1p sekitar 79 | Tidak |
| 6D | Diagnosis per horizon dan batas atas cuaca (bukan perbaikan) | Lihat bagian 3 | Tidak berlaku |
| 6E | Keragaman model dan *ensemble* | Tunggal terbaik MLP 72,20; E1 Ridge+RF 72,00; E2 +MLP 71,86 | E1, E2, E4 (+0,8 sampai +1,0) |

Pembacaan singkat:
* **1 sampai 4.** Semua selisih terhadap S0 negatif, kecuali RF pada S1 (+0,10, di bawah sd selisihnya 0,45). Fitur tambahan menurunkan RMSE latih, bukan RMSE validasi, sehingga celah latih-validasi melebar.
* **5.** Perbaikan Ridge setara selisih akibat memilih `alpha` lain (0,31), dan rata-rata tetangga berkorelasi 0,937 dengan PM2.5 stasiun sendiri. Fitur ini butuh PM2.5 stasiun lain saat prediksi, jadi makna "stasiun uji tidak terlihat" berubah dan belum diuji di stasiun uji.
* **6A.** Kapasitas lebih besar hanya menurunkan galat latih (66,97 menjadi 60,37), sehingga celah melebar.
* **6B.** MLP lebar tanpa berhenti dini mencapai RMSE latih 20 sampai 50 dengan validasi 89 sampai 104, yaitu *overfitting*. MLP horizon bantu (16 unit, `weight_decay=1`, *dropout* 0,3) mencapai 72,11 dengan celah 4,5 lawan 5,1 pada Ridge, tetapi dipilih dari 42 konfigurasi, dan terhadap kontrol satu keluaran (72,67) selisihnya 0,57 dengan sd selisih 0,92. Tidak meyakinkan.
* **6C.** Log1p dan akar kuadrat memburuk walau bias rata-rata dikoreksi (*smearing*). RF per stasiun menyempitkan celah hanya karena RMSE latih naik, dan tidak berlaku untuk stasiun baru.
* **6E.** Model lentur melebarkan celah (0,26 sampai 0,43) dengan validasi 74 sampai 85. Rata-rata Ridge+RF membaik 0,83 di 5 dari 5 *fold*, sedangkan *stacking* berurutan tidak membantu (72,70, bobot tidak stabil).

## 3. Diagnosis per horizon dan batas atas (6D)
Konfigurasi dibekukan untuk semua horizon. *Skill* Ridge, yaitu fraksi varians yang dijelaskan dibanding tebakan konstan, turun dari 0,94 (h=1) ke 0,20 (h=24) dan 0,05 (h=48). Kurvanya mendatar di semua horizon, termasuk h=1 yang sehat, sehingga kurva datar saja belum bukti *underfitting* (panel J).

Untuk batas atas, cuaca aktual jam t+24 ditambahkan ke F1. Cara ini **bocor secara desain** (nilai itu belum ada saat prediksi) dan hanya alat ukur, bukan kinerja model. RMSE h=24 turun dari 72,83 ke 60,36 (Ridge) dan dari 72,91 ke 61,51 (RF), sekitar 59 sampai 62 pada tiga keluarga model, hampir seluruhnya dari `TEMP`, `DEWP`, `PRES` (panel K). Angka ini optimistis, sebab prakiraan cuaca nyata punya galat sendiri yang tidak diuji.

## 4. Seluruh kurva dalam satu gambar
![Learning curve semua percobaan](../Hasil/Gambar/x_kurva_gabungan_percobaan.png)

*Gambar 1. Learning curve semua percobaan (rata-rata dan sd antar fold, validasi berurutan; garis putus-putus RMSE latih), dengan definisi singkat di tiap panel. Panel A adalah S0 (acuan), B sampai F Percobaan 1 sampai 5, G sampai I Percobaan 6A sampai 6C, J dan K Percobaan 6D (K bocor secara desain, hanya alat ukur), L Percobaan 6E. Pita sd lebar dan saling menutupi, jadi selisih kecil antar titik tidak terbaca sebagai perbedaan. Panel disusun dari PNG di `Hasil/Gambar/` oleh `susun_kurva_gabungan.py`, tanpa angka baru.*

## 5. Kesimpulan
* **Tidak ada perbaikan bermakna.** Yang lolos aturan baca (Ridge N1 dan N3, E1, E2, E4, MLP horizon bantu) hanya +0,13 sampai +1,0, kecil dibanding sd antar *fold* sekitar 19. Keyakinan tinggi bahwa tidak ada perbaikan besar (di atas 1 µg/m³), sedang untuk efek di bawah 1.
* **Dugaan batas informasi pada 24 jam, belum terbukti.** Model lebih lentur tidak membantu, celah Ridge kecil (5,86) sehingga bukan *overfitting*, dan cuaca aktual t+24 (diagnostik, bocor) menurunkan RMSE ke sekitar 60. Keyakinan sedang sampai tinggi. Konfigurasi tidak disetel per horizon dan hanya tiga keluarga model dicoba.
* **Jaringan saraf tidak membuat kurva seimbang pada galat lebih rendah.** Makin lentur, makin lebar celah dan makin tinggi RMSE validasi.
* **E1 (Ridge+RF, 72,00, celah 0,14) optimistis.** Ada 19 pembanding di 6E pada validasi yang sama, jadi keyakinan rendah bahwa selisihnya bertahan di stasiun uji. Tidak disarankan sebagai pengganti model final.
* **Kelemahan.** Validasi yang sama dipakai berkali-kali (50 perbandingan di 6C, 19 di 6E, 42 konfigurasi di 6B, dua kombinasi 6C dipilih sesudah melihat hasil). F1 sudah memuat siklik, jadi Percobaan 2 hanya menguji tambahan. Hiperparameter tidak ditala ulang dan umumnya hanya satu *seed*.
* **Status.** Eksplorasi validasi, bukan hasil final. Data uji tidak dibuka. Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah.

Gambar per percobaan tetap ada di `Hasil/Gambar/` dan tabel lengkap di `Hasil/Tabel/`.
