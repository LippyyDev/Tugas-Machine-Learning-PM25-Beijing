# Percobaan Mengatasi *Underfitting*

Penelitian ini mencoba enam kelompok cara untuk menurunkan galat prediksi PM2.5 24 jam ke depan: fitur tambahan, fitur stasiun tetangga, model yang lebih lentur, perlakuan target, gabungan model, dan diagnosis per horizon. Tidak satu pun menurunkan RMSE secara bermakna. Perbaikan terbaik hanya sekitar 0,8 dari 72,83, jauh di bawah simpangan baku RMSE antar *fold* yang sekitar 19. Artinya, galat yang tinggi itu tampaknya berasal dari terbatasnya informasi pada fitur yang ada, bukan dari model yang kurang kuat. Ini dugaan yang belum terbukti.

Semua angka disalin dari versi lengkap catatan ini (ada di riwayat git sebelum *commit* pemendekan) dan dari keluaran *notebook* masing-masing, tanpa angka baru selain bagian 6B, yang berasal dari keluaran `Eksplorasi Jaringan Saraf.ipynb`. Percobaan dijalankan pada validasi berurutan (5 *fold*, `gap=24`, fitur F1 29 kolom, Ridge `alpha=1000` dan RF konfigurasi beku 6.2) dan bukan hasil final. Data uji dan ketiga stasiun uji tidak dibuka.

## 1. Latar
*Learning curve* adalah grafik galat model terhadap jumlah data latih. Pada Ridge dan RF, kurva validasinya mendatar sejak sekitar 50 persen data latih, di RMSE 72,83 (Ridge) dan 72,91 (RF). Angka itu jauh di atas RMSE latih, tetapi masih di bawah model *naive* (86,82), yaitu tebakan sederhana tanpa belajar. Kurva yang mendatar pada galat setinggi ini cenderung menandakan *underfitting* (model terlalu sederhana untuk menangkap pola data) atau keterbatasan informasi pada fitur untuk horizon 24 jam. Percobaan di bawah menguji apakah kurva dapat diturunkan atau diseimbangkan pada galat yang lebih rendah. Pembandingnya S0, yaitu fitur awal dengan Ridge 72,83 dan RF 72,91.

![Learning curve Ridge dan random forest pada fitur awal (S0)](../Hasil/Gambar/t6_02_learning_curve.png)

*Gambar 1. Learning curve fitur awal (S0), rata-rata dan sd antar fold. Pita sd lebar dan saling menutupi, sehingga selisih kecil antar titik tidak dapat dibaca sebagai perbedaan.*

## 2. Ringkasan per percobaan
Kolom terakhir menyebut jenis perubahan pada tiap percobaan. Lolos atau tidaknya suatu perbaikan dinilai dengan "aturan baca": selisih rata-rata RMSE terhadap S0 harus positif, lebih besar daripada sd selisih berpasangan, dan membaik di minimal 4 dari 5 *fold*. Sd RMSE antar *fold* sendiri sekitar 19.

| Percobaan | Yang diuji | RMSE validasi (S0: Ridge 72,83, RF 72,91) | Kategori |
|---|---|---|---|
| 1 | Fitur *lag* dan *rolling* tambahan PM2.5 dan ko-polutan (S1 sampai S3) | Ridge 73,10 sampai 74,27; RF 72,81 sampai 73,31 | Ubah fitur |
| 2 | Siklik tambahan dan kalender (K1 sampai K3) | Ridge 73,06 sampai 73,48; RF 73,11 sampai 74,28 | Ubah fitur |
| 3 | `TEMP` dikurangi `DEWP` (T1) | Ridge 72,83; RF 73,01 | Ubah fitur |
| 4 | Interaksi musim dan model terpisah per musim (M1 sampai M4, P) | Ridge 73,09 sampai 73,62; RF 73,09 sampai 73,98 | Ubah fitur dan pemisahan data per musim |
| 5 | PM2.5 stasiun tetangga (N1 sampai N3) | Ridge 72,48 sampai 72,72; RF 72,89 sampai 73,08 | Ubah fitur (data lintas stasiun) |
| 6A | *Gradient boosting* tertala (LightGBM, XGBoost, HGB), validasi bersarang | Konfigurasi LightGBM terpilih 72,89; pemilihan bersarang 74,00 sampai 74,41 | Model baru dan *tuning* model |
| 6B | Jaringan saraf: MLP pada F1 (18 konfigurasi), GRU (8) dan TCN kausal (4) pada jendela 24 atau 72 jam, MLP dengan horizon bantu, dan tangga kapasitas; berhenti dini dari validasi-dalam | MLP 72,66 sampai 75,45; GRU 74,82 sampai 76,04; TCN 79,47 sampai 84,17; MLP horizon bantu 72,11 sampai 73,07 | Model baru (jaringan saraf) |
| 6C | Target, bobot sampel, dan loss (24 teknik, 50 perbandingan) | Terbaik c3 Ridge 72,35 dan RF 72,55; k1 pasca-hoc Ridge 72,22; log1p memburuk ke sekitar 79 | Ubah target dan pelatihan (bobot sampel, *loss*) |
| 6D | Diagnosis per horizon dan batas atas cuaca t+h (bukan upaya menurunkan RMSE) | Lihat bagian 3 | Diagnosis (bukan perbaikan) |
| 6E | Keragaman model dan *ensemble* | Tunggal terbaik MLP 72,20 (tidak lolos); E1 rata-rata Ridge+RF 72,00; E2 +MLP 71,86 | Model baru dan *ensemble* |

Hasil aturan baca per percobaan: tidak ada yang lolos secara bermakna pada percobaan 1 sampai 4, 6A, dan 6C. Pada percobaan 5 hanya Ridge N1 dan N3 yang lolos, secara teknis. Pada percobaan 6E yang lolos adalah E1, E2, dan E4 (+0,8 sampai +1,0), bukan model tunggal maupun *stacking*. Pada percobaan 6B hanya MLP dengan horizon bantu yang lolos (+0,6 sampai +0,7, tiga dari lima percobaan), tetapi dipilih sesudah melihat hasil dan tidak meyakinkan terhadap kontrolnya. Percobaan 6D tidak berlaku.

**Pembacaan per percobaan.**
* **1 sampai 4.** Semua selisih terhadap S0 negatif kecuali RF pada S1 (+0,10, di bawah sd selisihnya 0,45). Fitur tambahan menurunkan RMSE latih tetapi tidak RMSE validasi, sehingga celah latih-validasi (selisih galat keduanya) melebar dan kurva validasi tetap mendatar sejak sekitar 50 persen data (Gambar 2). Karena F1 sudah memuat siklik jam, hari dalam pekan, dan bulan, Percobaan 2 hanya menguji tambahannya.
* **5.** Hanya Ridge yang membaik kecil (N1 +0,35, N3 +0,13), setara dengan selisih akibat memilih `alpha` lain (0,31). Rata-rata tetangga juga berkorelasi 0,937 dengan PM2.5 stasiun sendiri, sehingga informasinya sebagian besar sudah ada. Fitur ini memerlukan PM2.5 stasiun lain saat prediksi, jadi makna "stasiun uji tidak terlihat" berubah, dan hal itu tidak diuji di stasiun uji.
* **6A.** Menaikkan kapasitas model hanya menurunkan galat latih (66,97 menjadi 60,37) tanpa menurunkan galat validasi, sehingga celah melebar. Pemilihan bersarang (konfigurasi dipilih pada validasi di dalam tiap *fold*) justru lebih buruk daripada Ridge, kemungkinan karena validasi dalam berisik (dugaan, belum diuji terpisah).
* **6B.** Menaikkan kapasitas hanya memperlebar celah: MLP (64,64) mencapai RMSE validasi 74,05 sampai 75,45 dengan celah 11,5 sampai 15,3, GRU 74,8 sampai 76,0, dan TCN 79,5 sampai 84,2 (epoch terbaik rata-rata hanya 1 sampai 5). Tanpa regularisasi dan tanpa berhenti dini, MLP lebar mencapai RMSE latih 20 sampai 50 dengan RMSE validasi 89 sampai 104. Itu *overfitting*, bukan kurva seimbang (Gambar 2b). Yang lolos aturan baca hanya MLP kecil dengan horizon bantu (16 unit, `weight_decay=1`, *dropout* 0,3): validasi 72,11 lawan Ridge 72,83 dan celah 4,5 lawan 5,1. Selisihnya sekitar 1 persen, dipilih dari 42 konfigurasi pada validasi yang sama, dan terhadap kontrol satu keluaran (72,67) selisihnya 0,57 dengan sd selisih 0,92, jadi tidak meyakinkan. Uji kausalitas (potong data di jam *t*, rusak data sesudahnya, kontrol bocor, kontrol target acak) lolos. Notebook `Notebook/Eksplorasi Jaringan Saraf.ipynb`, tabel `Hasil/Tabel/x6b_*.csv`.
* **6C.** Transformasi log1p dan akar kuadrat memburuk walau bias rata-ratanya dikoreksi (*smearing*), sebab bias pada PM2.5 tinggi tidak hilang. RF per stasiun menyempitkan celah hanya karena RMSE latihnya naik, dan cara ini tidak berlaku untuk stasiun baru.
* **6E.** Model yang lebih lentur melebarkan celah tanpa menurunkan galat validasi (celah 0,26 sampai 0,43, RMSE validasi 74 sampai 85). Rata-rata Ridge+RF membaik 0,83 di 5 dari 5 *fold*. *Stacking* berurutan (model kedua belajar menggabungkan prediksi model lain) tidak membantu: 72,70, dengan bobot yang tidak stabil.

![Learning curve S0, S1, dan S3 pada Ridge dan random forest](../Hasil/Gambar/x1_02_learning_curve_lag_rolling.png)

*Gambar 2. Learning curve S0 dibanding S1 dan S3 (Percobaan 1). Kurva validasi berimpit dan mendatar, kurva latih S3 turun sehingga celah melebar (Ridge 5,86 menjadi 8,73; RF 14,35 menjadi 17,23).*

![Peta RMSE latih dan validasi jaringan saraf](../Hasil/Gambar/x6b_01_peta_latih_valid.png)

*Gambar 2b (6B). RMSE latih (sumbu x, baris latih-dalam) dan validasi (sumbu y) semua konfigurasi jaringan saraf, rata-rata 5 fold dan seed, bersama Ridge dan RF. Titik yang berdekatan dengan diagonal berada di RMSE validasi sekitar 72. Titik yang turun di sumbu x (kapasitas besar tanpa berhenti dini) naik di sumbu y.*

## 3. Diagnosis per horizon dan batas atas (6D)
Bagian ini menanyakan satu hal: kurva 24 jam mendatar karena model kurang lentur, atau karena informasinya tidak cukup. Konfigurasi dibekukan untuk semua horizon (tidak disetel ulang per horizon). *Skill* model, yaitu fraksi varians yang dijelaskan dibanding tebakan konstan, turun mulus pada Ridge: 0,94 (h=1), 0,20 (h=24), dan 0,05 (h=48). Kurvanya juga mendatar di semua horizon, termasuk h=1 yang sehat. Karena itu, kurva mendatar saja belum cukup sebagai bukti *underfitting*.

![Learning curve Ridge dan RF per horizon](../Hasil/Gambar/x6d_02_learning_curve_per_horizon.png)

*Gambar 3. Learning curve per horizon (rata-rata dan sd antar fold, gap sama dengan horizon).*

Untuk mengukur batas atas, cuaca aktual pada jam target t+24 ditambahkan ke F1. Cara ini **bocor secara desain**, sebab nilai itu belum tersedia saat prediksi dibuat. Ia hanya alat ukur dan tidak boleh dilaporkan sebagai kinerja model. RMSE h=24 turun dari 72,83 ke 60,36 (Ridge) dan dari 72,91 ke 61,51 (RF), sekitar 59 sampai 62 pada ketiga keluarga model, hampir seluruhnya dari `TEMP`, `DEWP`, `PRES`. Penurunan itu makin besar pada horizon yang makin jauh (0,09 di h=1, 12,47 di h=24, 14,85 di h=48 pada Ridge). Angka ini optimistis, karena prakiraan cuaca nyata punya galat sendiri dan besarnya tidak diuji.

![Batas atas cuaca aktual pada h=24 dan learning curve dengan cuaca](../Hasil/Gambar/x6d_03_batas_atas_cuaca.png)

*Gambar 4. Kiri: RMSE validasi h=24 dengan cuaca aktual t+24 (bocor, bukan model). Kanan: learning curve h=24 tanpa dan dengan cuaca aktual.*

## 4. Kesimpulan
* **Tidak ada percobaan yang memperbaiki RMSE secara bermakna.** Yang lolos aturan baca hanya Ridge N1 dan N3 (+0,35 dan +0,13, Percobaan 5) gabungan E1, E2, E4 (+0,8 sampai +1,0, Percobaan 6E), dan MLP dengan horizon bantu (+0,6 sampai +0,7, Percobaan 6B). Semuanya kecil dibanding sd RMSE antar *fold* sekitar 19. Keyakinan tinggi bahwa tidak ada perbaikan besar (di atas 1 µg/m³), dan sedang untuk efek kecil di bawah 1 µg/m³.
* **Dugaan batas informasi pada 24 jam, belum terbukti.** Batas informasi berarti fitur yang tersedia tidak memuat cukup petunjuk untuk menurunkan galat lebih jauh. Percobaan 6D, 6A, dan 6E mengarah ke sana: model yang lebih lentur dengan F1 tidak membantu, celah Ridge kecil (5,86) sehingga bukan *overfitting*, dan cuaca aktual t+24 (diagnostik, bocor) menurunkan RMSE ke sekitar 60. Keyakinan sedang sampai tinggi. Buktinya belum pasti, sebab konfigurasi tidak disetel per horizon dan hanya tiga keluarga model yang dicoba.
* **Jaringan saraf tidak membuat kurva seimbang pada galat lebih rendah (6B).** Kurva latih dan validasi berdekatan hanya pada galat setara Ridge (sekitar 72), dan makin lentur modelnya makin lebar celah dan makin tinggi RMSE validasi. MLP dengan horizon bantu (72,11, celah 4,5) adalah satu-satunya sinyal kecil, dengan optimisme seleksi dan tanpa uji di stasiun uji. Keyakinan tinggi bahwa jaringan saraf tidak menurunkan galat lebih dari 1 µg/m³, dan rendah bahwa efek 0,7 itu nyata di data baru.
* **Rata-rata Ridge+RF (E1) hanya sekitar 1 persen dan optimistis.** RMSE-nya 72,00 lawan 72,83, dengan celah 0,14. E2 memuat MLP yang dipilih dari validasi, dan 6E membandingkan 19 model dan gabungan pada validasi yang sama. Keyakinan rendah bahwa selisihnya bertahan di stasiun uji, sehingga E1 tidak disarankan sebagai pengganti model final.
* **Kelemahan yang perlu diingat.** (1) Validasi yang sama dipakai berkali-kali, sehingga ada risiko seleksi (50 perbandingan di 6C, 19 di 6E, 42 konfigurasi di 6B, dan dua kombinasi 6C dipilih sesudah melihat hasil). (2) F1 sudah memuat siklik, jadi Percobaan 2 hanya menguji tambahan. (3) Fitur tetangga mengubah makna stasiun uji tidak terlihat. (4) Hiperparameter tidak ditala ulang untuk fitur atau teknik baru, dan umumnya hanya satu *seed*.
* **Status.** Semua ini eksplorasi di validasi dan bukan hasil final. Data uji tidak dibuka dan tidak dipakai memilih apa pun. Model final (Ridge 29 fitur, `alpha=1000`) tidak berubah.

Gambar lain dari percobaan ini tetap tersimpan di `Hasil/Gambar/` dan tabel lengkap di `Hasil/Tabel/`, tetapi tidak disematkan di sini.
