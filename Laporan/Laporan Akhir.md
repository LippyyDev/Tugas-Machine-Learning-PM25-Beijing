# Peramalan PM2.5 Beijing 24 Jam ke Depan

**Laporan Akhir Proyek Individu Pembelajaran Mesin**

**Nama:** Muhammad Alif Qadri | **NIM:** D082261018 | **Program:** Magister Teknik Informatika, Universitas Hasanuddin | **Mata kuliah:** Pembelajaran Mesin

> **Status berkas:** draf bertahap. Bagian 1 (Abstrak), 2 (Pendahuluan), 3 (Tinjauan pustaka), 4 (Data dan metodologi), 5 (Hasil), 6 (Pembahasan), 7 (Etika dan keterbatasan), dan 8 (Kesimpulan dan saran) sudah ditulis. Bagian 9 baru kerangka judul dan ditandai belum diisi. Bagian 10 (Daftar pustaka) sudah memuat rujukan yang dikutip dan diletakkan paling akhir atas permintaan penulis.

## 1. Abstrak

Peramalan konsentrasi PM2.5 untuk 24 jam ke depan berguna bagi pembatasan paparan polusi udara. Evaluasinya menghadapi tiga tantangan, yaitu nilai hilang pada sensor, validasi berurutan waktu, dan pergeseran distribusi antarstasiun. Penelitian ini mengkaji peramalan tersebut sebagai tugas regresi deret waktu pada *dataset* Beijing Multi-Site Air Quality (UCI), yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017). Nilai hilang pada fitur diisi median di dalam *pipeline* pada setiap *fold*, model dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, dan pelatihan memakai 9 stasiun. Pengujian dilakukan pada 20% periode terakhir dari seluruh 12 stasiun, termasuk 3 stasiun yang tidak dipakai dalam pelatihan. Pada validasi, RMSE Ridge adalah 72,83 ± 19,38 µg/m³ dan *naive forecast* 86,82 ± 24,70. Pada data uji, RMSE Ridge 72,27 dan *naive* 88,16, dengan Ridge lebih rendah di semua 12 stasiun. *Random forest* mencapai 71,72, selisih kecil yang jauh di bawah simpangan baku antar-*fold*. Eksplorasi tambahan model hanya menurunkan RMSE validasi sekitar 1 µg/m³ atau kurang, sehingga galat diduga bersumber dari keterbatasan informasi pada fitur, meskipun belum terbukti. Galat terbesar muncul pada musim dingin (RMSE 106,2 lawan 39,0 pada musim panas). Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji.

## 2. Pendahuluan

Partikel halus PM2.5 adalah partikulat di udara dengan diameter aerodinamis 2,5 mikrometer (µm) atau kurang, yang berasal dari sumber alami seperti kebakaran dan badai debu maupun dari pembakaran bahan bakar dan proses industri [1]. Partikel ini dapat masuk ke saluran pernapasan dan, melalui aliran darah, mencapai sistem organ lain, sehingga pajanannya dikaitkan dengan penyakit pernapasan dan kardiovaskular, dengan anak-anak serta lansia sebagai kelompok yang lebih rentan [1], [2]. Karena itu, prediksi konsentrasi PM2.5 yang akurat dipandang penting untuk melindungi kesehatan masyarakat [3]. Peramalan 24 jam ke depan memberi waktu bagi warga untuk mengatur aktivitas di luar ruangan serta bagi otoritas kesehatan lingkungan untuk menyiapkan imbauan. Penelitian terbaru pada data stasiun pemantau Beijing memakai model berbasis *transformer*, misalnya untuk memperkirakan PM2.5 per jam dari data 24 jam sebelumnya pada 12 stasiun [4]. Penelitian ini memakai *dataset* Beijing Multi-Site Air Quality dari UCI, yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017) dan telah dipakai untuk peramalan 24 langkah waktu ke depan dengan model berbasis *transformer* [5]. Namun, tinjauan atas 118 makalah menyebut belum adanya standar evaluasi yang seragam [3], padahal evaluasi yang keliru dapat membuat metode yang kurang baik tampak kompetitif [6]. Kesenjangan itu tampak pada tiga tantangan data. Pertama, sensor tidak selalu merekam data, sehingga PM2.5 kosong pada 2,16% jam pengamatan di 9 stasiun pelatihan, dengan rentang kosong terpanjang 343 jam. Pengaruh pilihan imputasi (pengisian nilai kosong) terhadap prediksi kualitas udara telah dikaji [7], tetapi imputasi yang memakai nilai sesudah rentang kosong akan membocorkan informasi masa depan. Kedua, data berurutan waktu harus dibagi dengan menjaga kronologi, karena kebocoran data (informasi dari masa depan ikut terpakai saat melatih model) dapat terjadi lewat pembagian maupun praproses [6]. Kebocoran data juga meluas pada penelitian berbasis *machine learning* dan menghasilkan skor yang terlalu optimistis [8]. Ketiga, karakteristik data berbeda antarstasiun (pergeseran distribusi), sehingga model perlu diuji pada stasiun yang tidak dipakai untuk melatihnya.

Penelitian ini bertujuan meramalkan PM2.5 pada 24 jam ke depan dengan regresi deret waktu. Penelitian ini menjawab tiga pertanyaan: seberapa besar regresi Ridge dan *random forest* dapat menurunkan RMSE (akar rerata kuadrat galat, dalam µg/m³) dibandingkan *naive forecast* (prediksi bahwa PM2.5 24 jam lagi sama dengan PM2.5 saat ini) dalam evaluasi yang bebas kebocoran, apakah kinerjanya menurun pada stasiun yang tidak dipakai untuk pelatihan, dan pada kondisi apa galat terkonsentrasi beserta penyebabnya yang paling mungkin. Model dilatih pada 9 dari 12 stasiun dengan 80% periode awal, dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, lalu diuji satu kali pada 20% periode terakhir dari seluruh 12 stasiun, termasuk Dingling, Wanliu, dan Shunyi yang tidak dipakai dalam pelatihan. Penelitian ini tidak mengusulkan model baru, dan kontribusinya ada tiga: desain evaluasi bebas kebocoran, pelaporan hasil beserta keterbatasannya secara transparan, serta analisis kesalahan dan aspek etika. Ridge mencapai RMSE 72,27 pada data uji, 18,0% lebih baik daripada *naive* (88,16) dan lebih baik di semua 12 stasiun. Eksplorasi tambahan model hanya menurunkan RMSE validasi sekitar 1 µg/m³ atau kurang, dan galat terkonsentrasi pada musim dingin serta puncak polusi. Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji. Data uji dibuka satu kali untuk evaluasi akhir, dan satu pembukaan tambahan dipakai hanya untuk analisis kepentingan fitur sebagai pengecualian protokol.

## 3. Tinjauan pustaka

Sejumlah penelitian pada data stasiun pemantau Beijing memakai model berbasis *transformer*. Cui dkk. [4] memperkirakan PM2.5 per jam dari data 24 jam sebelumnya pada 12 stasiun dari China Meteorological Data Network, dan *transformer* menghasilkan MAPE serta MSE yang lebih rendah daripada CNN-LSTM-*attention*. Zhang dan Awang [5] meramalkan 24 langkah waktu pada *dataset* Beijing Multi-Site Air Quality dengan ST-*iTransformer*, dan RMSE serta MAE-nya masing-masing 2,57% dan 2,70% lebih rendah daripada *iTransformer*.

Penelitian lain pada *dataset* yang sama berfokus pada horizon yang lebih pendek. Chauhan dkk. [9] menggabungkan jaringan saraf graf, GRU, dan atensi fitur untuk meramalkan satu langkah waktu, dengan RMSE 21,66 dan R² 93,23%. Li dkk. [10] memakai CNN-BiLSTM dengan CBAM, dengan RMSE 18,90 (R² 0,9397) pada satu langkah dan 37,33 (R² 0,6981) pada jam ke-13 sampai ke-18. R² bernilai 1 untuk prediksi sempurna dan 0 jika tidak lebih baik daripada memakai nilai rerata sebagai prediksi.

Pada horizon 24 jam, Xie dan Tummala [11] membandingkan enam algoritma, yaitu CatBoost, AdaBoost, XGBoost, LightGBM, GBM, dan *random forest*. RMSE-nya berkisar 97,02 sampai 99,78 dengan R² terbaik 0,078 ± 0,061 pada CatBoost, dan selisih antaralgoritma hanya sekitar 2 sampai 3%. Angka pada kelima penelitian itu berasal dari horizon, periode uji, stasiun, dan metrik yang berbeda sehingga tidak dapat dibandingkan langsung. Namun, galat naik tajam seiring horizon, sehingga hasil pada horizon pendek tidak dapat dijadikan acuan untuk 24 jam. Temuan [11] sejalan dengan pilihan penelitian ini untuk memakai model linear yang sederhana, yaitu Ridge, dengan *naive forecast* sebagai pembanding.

Praktik praproses dan validasi beragam. Nilai hilang diisi dengan rerata hari sebelum dan sesudahnya pada [5], interpolasi linear dua arah pada [9], dan rerata nilai sebelum dan sesudahnya pada [10]. Ketiganya memakai nilai yang muncul sesudah celah, padahal urutan pengisian terhadap pembagian data tidak dijelaskan dengan tegas, sehingga kebocoran informasi masa depan belum dapat disingkirkan. Urutan pembagian data juga tidak dinyatakan pada [5] dan [10], dan [10] tidak memakai set validasi. Penelitian [11] memakai pembagian kronologis 70/30 serta imputasi dan penskalaan di dalam tiap *fold*, tetapi tidak melaporkan jeda antara data latih dan validasi. Baik [5] maupun [11] tidak memakai *naive forecast* sebagai pembanding, dan pada [5] RMSE hanya berbeda 2,8% antara pelatihan dengan 3 dan 12 stasiun, yang belum menjadi pengujian pada stasiun yang dikeluarkan dari pelatihan.

Di antara penelitian tersebut, belum ada yang pada horizon 24 jam sekaligus memakai jeda validasi sebesar horizon, imputasi kausal (hanya memakai nilai sebelum waktu prediksi) di dalam *pipeline*, pembanding *naive*, pengujian pada stasiun yang tidak dipakai untuk pelatihan, dan pelaporan hasil negatif. Penelitian ini mengisi celah tersebut.

## 4. Data dan metodologi

### 4.1 Dataset dan pembagian data

Penelitian ini memakai *dataset* Beijing Multi-Site Air Quality [12], yaitu data per jam dari 12 stasiun pemantau (1 Maret 2013 sampai 28 Februari 2017) sebanyak 420.768 baris dan 18 kolom (Tabel 1). Targetnya PM2.5. Pada data latih, PM2.5 kosong pada 2,16% jam (rentang terpanjang 343 jam) dan sebarannya miring ke kanan (median 57, rata-rata 81,1 µg/m³). Nilai ekstrem dipertahankan karena lonjakan terjadi serempak di banyak stasiun.

**Tabel 1.** Kolom *dataset* dan persentase nilai hilang pada data latih 9 stasiun.

| Kelompok | Kolom | Satuan | Hilang (%) |
|---|---|---|---|
| Target | `PM2.5` | µg/m³ | 2,16 |
| Polutan lain | `PM10`, `SO2`, `NO2`, `CO`, `O3` | µg/m³ | 1,58 sampai 5,22 |
| Cuaca | `TEMP`, `PRES`, `DEWP`, `RAIN`, `WSPM` | °C, hPa, °C, mm, m/s | 0,04 |
| Arah angin | `wd` (16 arah) | - | 0,16 |
| Waktu dan stasiun | `year`, `month`, `day`, `hour`, `station`, `No` | - | tidak ada |

Data dibagi menurut waktu dan stasiun dengan aturan yang ditetapkan sebelum data uji dibuka (Tabel 2, Gambar 1). Satu batas waktu, 12 Mei 2016 pukul 19.00, berlaku untuk semua stasiun: 80% jam awal untuk latih dan 20% jam akhir (sekitar 9,5 bulan) untuk uji. Sembilan stasiun melatih model, sedangkan Dingling, Wanliu, dan Shunyi hanya muncul pada pengujian untuk menilai model pada lokasi baru. Ketiganya dipilih dari urutan ke-1, ke-6, dan ke-12 menurut jarak Wasserstein, yaitu ukuran perbedaan sebaran PM2.5 sebuah stasiun terhadap 11 stasiun lain, yang dihitung dari data sebelum batas waktu. Pembagian murni per stasiun dihindari karena korelasi PM2.5 antarstasiun pada jam yang sama bernilai median 0,88, sehingga informasi dapat bocor lewat waktu.

**Tabel 2.** Pembagian baris data mentah (total 420.768). Angka dalam kurung pada stasiun uji adalah jarak Wasserstein (µg/m³).

| | 80% waktu awal | 20% waktu akhir |
|---|---|---|
| 9 stasiun latih | Latih: 252.459 baris | Uji: 63.117 baris |
| 3 stasiun uji: Dingling (14,4), Wanliu (5,0), Shunyi (0,9) | Tidak dipakai: 84.153 baris | Uji: 21.039 baris |

![Diagram pembagian data menjadi latih, uji, dan tidak dipakai](../Hasil/Gambar/t2_02_pembagian_data.png)

**Gambar 1.** Pembagian data menurut stasiun dan periode. Nilai PM2.5 data uji tidak dibuka.

### 4.2 Praproses dan fitur

Targetnya PM2.5 pada jam t+24, dan 29 fitur (Tabel 3) dihitung hanya dari data sampai jam t pada tiap stasiun. Baris latih yang targetnya jatuh di periode uji dibuang, sehingga tersisa 246.798 baris latih dan 82.151 baris uji yang disimpan tanpa dibuka. Baris bertarget kosong dibuang, sedangkan fitur kosong diisi median data latih dan distandardisasi dengan `StandardScaler`, keduanya dilatih ulang pada tiap *fold* di dalam *pipeline*. *Forward fill* dan interpolasi tidak dipakai karena melihat nilai sesudah celah, dan pengisian 0 sampai 24 jam hanya mengubah RMSE validasi Ridge paling banyak 0,07, jauh di bawah simpangan baku antar *fold* (sekitar 19,6 sampai 19,8). Nama stasiun tidak dipakai sebagai fitur.

**Tabel 3.** Daftar 29 fitur. *Lag* adalah nilai beberapa jam sebelumnya, dan *rolling mean* adalah rata-rata pada jendela jam terakhir. Fitur siklik berupa pasangan sinus dan kosinus.

| Kelompok | Jumlah | Isi |
|---|---|---|
| Polutan dan cuaca jam t | 11 | `PM2.5`, `PM10`, `SO2`, `NO2`, `CO`, `O3`, `TEMP`, `PRES`, `DEWP`, `RAIN`, `WSPM` |
| *Lag* PM2.5 | 7 | 1, 2, 3, 6, 12, 24, 48 jam |
| *Rolling mean* PM2.5 | 3 | Jendela 6, 24, 72 jam |
| Arah angin (siklik) | 2 | `wd` |
| Kalender (siklik) | 6 | Jam, hari dalam pekan, bulan |

### 4.3 Skema validasi

Model dipilih dengan `TimeSeriesSplit` lima *fold* berjeda (`gap`) 24 jam pada jam unik data latih 9 stasiun, sehingga semua stasiun pada jam yang sama berada di sisi yang sama (Gambar 2). Jendela latih melebar dan selalu lebih awal daripada periode validasi. Jeda 24 jam diperlukan karena target adalah PM2.5 24 jam sesudahnya: tanpa jeda, target baris latih terakhir jatuh di periode validasi, padahal nilainya muncul sebagai fitur *lag* di data validasi. Baris validasi yang PM2.5 jam t-nya kosong dibuang pada semua model agar dibandingkan pada baris yang sama dengan *naive forecast*.

![Lima fold TimeSeriesSplit dan posisi data uji pada sumbu waktu](../Hasil/Gambar/t3_01_fold_validasi.png)

**Gambar 2.** Lima *fold* validasi berurutan waktu. Data uji berada sesudah semua periode validasi.

### 4.4 Model, metrik, dan protokol data uji

Tiga model dibandingkan. *Naive forecast* menebak PM2.5 24 jam lagi sama dengan nilai sekarang. Ridge, yaitu regresi linear dengan penalti ukuran bobot (`alpha`), menjadi model final karena sederhana, dengan `alpha` 0,1 sampai 1000 dicoba dan 1000 terpilih. *Random forest*, yaitu 100 pohon keputusan yang hasilnya dirata-ratakan, menjadi pembanding dengan enam konfigurasi (`min_samples_leaf` 10, 50, 200 dan `max_features` 0,33, 0,6), dan terpilih 200 serta 0,33. *Grid* ditulis sebelum hasil dilihat, dan pilihan didasarkan pada RMSE rata-rata lima *fold* terendah.

Metrik utamanya RMSE (*root mean square error*), yaitu akar rata-rata kuadrat selisih nilai aktual dan prediksi dalam µg/m³, karena galat besar dihukum lebih berat dan paling merugikan saat polusi tinggi diprediksi rendah. MAE (*mean absolute error*), yaitu rata-rata selisih mutlaknya, menjadi pendamping.

Konfigurasi dibekukan pada *commit* `f3b811f` sebelum data uji dibuka satu kali untuk evaluasi final (29 November 2026). Setiap pembukaan berkas uji dicatat pada log, dan penjaga pada kode mencegah pembukaan ganda yang tidak disengaja. Terdapat satu pengecualian: pada 30 November 2026 berkas uji dibuka kedua kalinya untuk menghitung kepentingan fitur Ridge tanpa melatih ulang model. Statistik ringkas periode uji juga telah dilihat pada 7 dan 15 November 2026, tetapi tidak dipakai untuk memilih fitur, model, atau pengaturan.

## 5. Hasil

### 5.1 Perbandingan model

Tabel 4 merangkum kinerja ketiga model pada validasi dan pada data uji. Pada validasi lima *fold*, *naive forecast* menghasilkan RMSE 86,82 ± 24,70 µg/m³ dan MAE 59,39 ± 16,53 µg/m³. Ridge dan *random forest* mengungguli *naive* pada kelima *fold*, dengan RMSE masing-masing 72,83 ± 19,38 dan 72,91 ± 19,40, atau penurunan sekitar 16%. Kedua model hampir setara: selisih RMSE berpasangan antara keduanya rata-rata 0,08 (simpangan baku 1,15), dan *random forest* lebih baik pada 3 dari 5 *fold*. RMSE Ridge antar *fold* berkisar 50 sampai 93 dan lebih tinggi pada *fold* musim dingin.

**Tabel 4.** Perbandingan model pada validasi (rata-rata ± simpangan baku lima *fold*, 9 stasiun latih) dan pada data uji menurut kelompok stasiun. Satuan RMSE dan MAE adalah µg/m³. Perbaikan adalah penurunan RMSE relatif terhadap *naive*.

| Data | Model | RMSE | MAE | Perbaikan (%) |
|---|---|---|---|---|
| Validasi | *Naive forecast* | 86,82 ± 24,70 | 59,39 ± 16,53 | - |
| | Ridge (final) | 72,83 ± 19,38 | 54,51 ± 13,00 | 16,1 |
| | *Random forest* | 72,91 ± 19,40 | 54,38 ± 13,32 | 16,0 |
| Uji, 9 stasiun latih | *Naive forecast* | 89,66 | 58,51 | - |
| | Ridge (final) | 73,66 | 51,23 | 17,8 |
| | *Random forest* | 73,12 | 49,84 | 18,4 |
| Uji, 3 stasiun uji | *Naive forecast* | 83,48 | 54,83 | - |
| | Ridge (final) | 67,88 | 48,13 | 18,7 |
| | *Random forest* | 67,31 | 46,91 | 19,4 |
| Uji, seluruh 12 stasiun | *Naive forecast* | 88,16 | 57,59 | - |
| | Ridge (final) | 72,27 | 50,46 | 18,0 |
| | *Random forest* | 71,72 | 49,11 | 18,7 |

Gambar 3 memperlihatkan *learning curve*, yaitu RMSE latih dan validasi terhadap persentase data latih yang dipakai. Pada Ridge, RMSE validasi turun dari 74,22 dengan 50% data latih menjadi 72,83 dengan 100% data, sedangkan RMSE latihnya 66,97 pada 100% data. Pada *random forest*, RMSE validasi 72,91 dan RMSE latih 58,56 pada 100% data.

![Learning curve RMSE latih dan validasi untuk Ridge dan random forest](../Hasil/Gambar/t6_02_learning_curve.png)

**Gambar 3.** *Learning curve* Ridge (kiri) dan *random forest* (kanan): rata-rata ± simpangan baku antar *fold* validasi. Garis putus-putus oranye adalah RMSE validasi *naive*.

Pada data uji, Ridge menghasilkan RMSE 72,27 µg/m³ dan MAE 50,46 µg/m³ pada 80.704 baris dari 12 stasiun. RMSE itu 18,0% lebih rendah daripada *naive* (88,16 dan 57,59 untuk RMSE dan MAE), dan Ridge lebih rendah di semua 12 stasiun. Penurunan RMSE terhadap *naive* sebesar 17,8% pada 9 stasiun latih dan 18,7% pada 3 stasiun uji. *Random forest* sedikit lebih rendah daripada Ridge (RMSE 71,72, selisih 0,55 atau 0,8%), dengan RMSE lebih kecil di 11 dari 12 stasiun dan MAE lebih kecil di 12 dari 12 stasiun. Selisih itu jauh di bawah simpangan baku antar *fold*, dan Ridge tetap menjadi model final sesuai aturan yang ditetapkan sebelum data uji dibuka. Tabel 5 menyajikan hasil pada tiga stasiun uji. Ridge lebih rendah daripada *naive* di ketiganya, dengan RMSE terendah di Dingling (58,62) dan tertinggi di Shunyi (73,02). Interpretasi hasil dibahas pada Bagian 6.

**Tabel 5.** RMSE dan MAE data uji pada tiga stasiun uji (µg/m³).

| Stasiun | Model | RMSE | MAE |
|---|---|---|---|
| Dingling | *Naive forecast* | 73,16 | 48,79 |
| | Ridge (final) | 58,62 | 42,53 |
| | *Random forest* | 58,24 | 42,10 |
| Wanliu | *Naive forecast* | 86,01 | 57,07 |
| | Ridge (final) | 71,00 | 51,08 |
| | *Random forest* | 70,33 | 48,85 |
| Shunyi | *Naive forecast* | 90,23 | 58,55 |
| | Ridge (final) | 73,02 | 50,70 |
| | *Random forest* | 72,40 | 49,72 |

### 5.2 Eksplorasi tambahan

Sembilan kelompok eksplorasi tambahan dijalankan hanya pada validasi (Tabel 6) dan tidak mengubah model final. Kelompok itu mencakup lima perubahan fitur, model yang lebih lentur (*gradient boosting* dan jaringan saraf), teknik target, bobot sampel, dan fungsi kerugian, serta model tunggal lain dan rata-rata beberapa model (*ensemble*). Perbaikan RMSE validasi terbesar adalah 0,83 pada rata-rata Ridge dan *random forest* yang ditetapkan sebelumnya, dan 0,98 bila MLP yang dipilih dari validasi ditambahkan. Besarnya sekitar 1% dan jauh di bawah simpangan baku RMSE antar *fold* yang sekitar 19. Pada kelompok 1 sampai 6, perbaikan terbaik hanya 0,35, yaitu pada Ridge dengan PM2.5 stasiun tetangga sebagai fitur. Sebagian besar upaya tidak membaik, dan model yang lebih lentur memperlebar jarak antara galat latih dan validasi.

Tiga upaya memenuhi kriteria perbaikan yang ditetapkan sebelumnya secara teknis, yaitu selisih positif yang lebih besar daripada simpangan baku selisih berpasangan dan perbaikan pada minimal 4 dari 5 *fold*: Ridge dengan PM2.5 stasiun tetangga, rata-rata beberapa model, dan MLP dengan horizon bantu. Ketiganya dipilih dari validasi yang telah dipakai berulang kali dan belum diuji pada stasiun uji, sehingga tidak dijadikan dasar untuk mengganti model final.

**Tabel 6.** Eksplorasi tambahan pada validasi lima *fold*. RMSE validasi dalam µg/m³ (acuan: Ridge 72,83, *random forest* 72,91). Nilai pada kelompok 7 sampai 9 adalah nilai terbaik atau rentang seluruh konfigurasi.

| No. | Yang diuji | RMSE validasi |
|---|---|---|
| 1 | Tambahan *lag* dan *rolling mean* PM2.5 | Ridge 73,10 sampai 74,27; RF 72,81 sampai 73,31 |
| 2 | Tambahan fitur siklik dan kalender | Ridge 73,06 sampai 73,48; RF 73,11 sampai 74,28 |
| 3 | `TEMP` dikurangi `DEWP` | Ridge 72,83; RF 73,01 |
| 4 | Interaksi musim | Ridge 73,09 sampai 73,62; RF 73,09 sampai 73,98 |
| 5 | PM2.5 stasiun tetangga sebagai fitur | Ridge 72,48 sampai 72,72; RF 72,89 sampai 73,08 |
| 6 | *Gradient boosting* | LightGBM terpilih 72,89; pemilihan bersarang 74,00 sampai 74,41 |
| 7 | Jaringan saraf (terbaik tiap model) | MLP 72,66; MLP dengan horizon bantu 72,11; GRU 74,82; TCN kausal 79,47 |
| 8 | Teknik target, bobot sampel, dan kerugian | Ridge 72,22 sampai 86,65; RF 72,55 sampai 79,01 |
| 9 | Model tunggal lain dan *ensemble* | Model tunggal 72,20 sampai 84,58; rata-rata Ridge dan RF 72,00; ditambah MLP 71,86; *stacking* 72,70 |

## 6. Pembahasan

### 6.1 Diagnosis bias dan varians

*Learning curve* pada Gambar 3 mendatar: ketika data latih digandakan, RMSE validasi Ridge hanya turun 1,39 µg/m³ (dari 74,22 menjadi 72,83), dan jarak antara RMSE latih dan validasinya kecil, yaitu 5,86 µg/m³ atau 0,08 secara relatif. Kurva yang mendatar saja belum menunjukkan bahwa model kekurangan kapasitas, karena kurva serupa juga muncul pada horizon satu jam yang kinerjanya baik (Bagian 6.3).

Diagnosis ini karenanya bertumpu pada tiga temuan lain yang searah. Pertama, *random forest* yang jauh lebih lentur menurunkan RMSE latih menjadi 58,56 dan melebarkan jarak menjadi 14,35, tetapi RMSE validasinya (72,91) tidak lebih rendah daripada Ridge. Kedua, tidak ada eksplorasi pada Tabel 6 yang menurunkan RMSE lebih dari 0,98 (sekitar 1%), sedangkan simpangan baku RMSE pada kelima *fold* sekitar 19, dan model yang lebih lentur seperti *gradient boosting* dan jaringan saraf justru memperlebar jarak antara galat latih dan validasi. Ketiga, dua keluarga model dengan sifat yang berbeda menghasilkan RMSE yang hampir sama. Pola ini lebih sesuai dengan keterbatasan informasi pada fitur yang tersedia daripada dengan varians tinggi atau kapasitas model yang kurang. Keyakinan atas kesimpulan ini sedang sampai tinggi, karena sebagian besar eksplorasi mengubah satu hal dalam satu waktu, dan validasi yang sama telah dipakai berulang kali.

### 6.2 Analisis galat

Galat pada data uji terkonsentrasi pada musim dingin dan puncak polusi. RMSE Ridge mencapai 106,17 µg/m³ pada musim dingin, sedangkan pada musim panas hanya 39,05. Sepuluh persen galat terbesar menyumbang 63,8% jumlah kuadrat galat, dan 74% di antaranya terjadi pada musim dingin yang hanya mencakup 31% data. Risiko utama adalah prediksi yang terlalu rendah pada polusi tinggi, sebagaimana diperlihatkan Gambar 4 yang membandingkan RMSE Ridge dan *naive* menurut rentang PM2.5 aktual. Pada 3.660 jam dengan PM2.5 di atas 250 µg/m³, Ridge hanya mendeteksi 1,2% jam tersebut, rata-rata prediksinya 147,2 dibanding rata-rata aktual 349,1, dan RMSE-nya (222,23) lebih tinggi daripada *naive* (190,65). Pengelompokan menurut nilai aktual membuat galat pada rentang ekstrem tampak lebih besar dan lebih condong ke satu arah, karena rentang itu dipilih dari hasil yang sudah diketahui. Karena itu, Gambar 4 lebih tepat dibaca sebagai petunjuk arah kesalahan, bukan sebagai ukuran risiko yang sebenarnya.

![RMSE data uji menurut rentang PM2.5 aktual untuk Ridge dan naive](../Hasil/Gambar/t7_03_rmse_menurut_rentang.png)

**Gambar 4.** RMSE data uji Ridge dan *naive* menurut rentang PM2.5 aktual (µg/m³).

Pada perbandingan stasiun, Ridge lebih rendah daripada *naive* di semua 12 stasiun. Penurunan RMSE pada tiga stasiun uji (18,7%) tidak lebih kecil daripada pada sembilan stasiun latih (17,8%), sehingga pada ketiga stasiun yang dipilih belum terlihat penurunan kinerja akibat pergeseran distribusi. RMSE per stasiun berkisar 58,6 (Dingling) sampai 80,5 (Dongsi) dan berkorelasi 0,98 dengan rata-rata PM2.5 stasiun, sehingga selisih absolut itu sejalan dengan tingkat polusi stasiun. Temuan ini terbatas pada tiga stasiun uji dan satu periode uji yang tidak mencakup Maret sampai awal Mei.

### 6.3 Keterbatasan informasi pada horizon 24 jam

Pada horizon yang makin panjang, kemampuan fitur dasar menjelaskan variasi PM2.5 menurun cepat. Tabel 7 menunjukkan bahwa *skill* Ridge, yaitu fraksi varians yang dijelaskan relatif terhadap tebakan konstan berupa rerata data latih, turun dari 0,94 pada horizon 1 jam menjadi 0,20 pada 24 jam dan 0,05 pada 48 jam. Untuk menguji apakah informasi cuaca masa depan berperan, Ridge dilatih ulang dengan tambahan cuaca aktual pada jam target (t+h). RMSE pada horizon 24 jam turun dari 72,83 menjadi 60,36 (17,1%) pada kelima *fold*, hampir seluruhnya berasal dari `TEMP`, `DEWP`, dan `PRES`, dan penurunannya bertambah besar seiring horizon (0,09 pada 1 jam).

**Tabel 7.** Ridge dengan fitur dasar dan dengan tambahan cuaca aktual pada jam t+h, hanya pada validasi (µg/m³). Cuaca aktual tidak tersedia saat prediksi dibuat, sehingga tabel ini adalah alat ukur dan bukan model yang dapat dipakai. Sumber: `Notebook/Eksplorasi Diagnosis Horizon.ipynb` dan `Hasil/Tabel/x6d_*`.

| Horizon (jam) | *Skill* terhadap tebakan konstan | RMSE fitur dasar | RMSE + cuaca aktual t+h | Penurunan |
|---|---|---|---|---|
| 1 | 0,94 | 19,42 | 19,33 | 0,09 |
| 3 | 0,79 | 36,79 | 35,46 | 1,33 |
| 6 | 0,61 | 50,36 | 46,23 | 4,13 |
| 12 | 0,39 | 63,48 | 54,87 | 8,61 |
| 24 | 0,20 | 72,83 | 60,36 | 12,47 |
| 48 | 0,05 | 79,38 | 64,53 | 14,85 |

Penurunan ini cenderung terlalu optimistis, karena cuaca pada jam yang sama berpasangan langsung dengan PM2.5 jam itu, sedangkan prakiraan cuaca yang nyata mengandung galat. Percobaan ini hanya dijalankan pada validasi, dengan konfigurasi yang tidak disetel ulang untuk horizon lain dan satu nilai *random seed*. Hasilnya mendukung dugaan bahwa batas kinerja pada 24 jam terutama berasal dari cuaca yang belum diketahui saat prediksi dibuat, tetapi tidak membuktikan hubungan sebab akibat. Dugaan ini sejalan secara umum dengan [10] dan [11], yang melaporkan galat naik seiring horizon dan selisih antaralgoritma yang kecil pada 24 jam. Apakah prakiraan cuaca eksternal dapat menurunkan galat pada 24 jam belum diuji, sehingga hal itu hanya dapat disebut sebagai arah penelitian lanjutan.

## 7. Etika dan keterbatasan

### 7.1 Keterbatasan

Penelitian ini memakai satu *dataset* dari satu kota, yaitu 12 stasiun di Beijing pada Maret 2013 sampai Februari 2017, sehingga hasilnya belum dapat digeneralisasi ke kota atau periode lain. Fitur hanya mencakup data sampai jam t tanpa prakiraan cuaca, dan kinerja pada horizon 24 jam dibatasi oleh informasi itu (Bagian 6.3). Tiga stasiun uji hanya merupakan tiga contoh, bukan perkiraan umum untuk stasiun lain. Periode uji sekitar 9,5 bulan dan tidak mencakup Maret sampai awal Mei, sedangkan validasi hanya memakai satu skema, yaitu lima *fold* berurutan dengan jeda 24 jam. Galat terbesar muncul pada musim dingin dan polusi tinggi, tempat model cenderung memprediksi terlalu rendah (Bagian 6.2). Protokol data uji juga memiliki satu pengecualian, yaitu berkas uji dibuka kedua kalinya pada 30 November 2026 untuk menghitung kepentingan fitur Ridge, tanpa melatih ulang model dan tanpa dipakai untuk memilih fitur atau pengaturan.

### 7.2 Upaya mengatasi *underfitting*

Karena kurva validasi mendatar pada galat yang tinggi, sembilan kelompok upaya dilakukan untuk menurunkan galat (Tabel 6), seluruhnya hanya pada validasi dan tanpa membuka data uji. Hasilnya tidak mengubah kesimpulan: RMSE validasi turun paling banyak sekitar 1 µg/m³, atau sekitar 1%, dan jauh di bawah simpangan baku antar *fold* yang sekitar 19. Dari 50 perbandingan teknik target, bobot, dan kerugian, tidak ada yang memenuhi kriteria perbaikan pada Bagian 5.2, sedangkan tiga upaya yang memenuhinya secara teknis belum diuji pada stasiun uji. Selain itu, upaya yang menaikkan kapasitas model hanya memperlebar jarak antara galat latih dan validasi. Karena itu model final tetap Ridge, dan tidak ada penyetelan ulang berdasarkan skor uji. Upaya yang paling mungkin menurunkan galat lebih lanjut adalah penambahan prakiraan cuaca eksternal (Bagian 6.3), tetapi hal itu belum diuji.

### 7.3 Etika

Data berasal dari UCI *Machine Learning Repository* [12] dengan lisensi CC BY 4.0 dan berisi pengukuran polutan serta cuaca per stasiun, tanpa data pribadi. Model memakai 29 fitur tanpa nama stasiun, koordinat, atau atribut demografi. Risiko yang paling relevan adalah prediksi yang terlalu rendah saat polusi tinggi: Ridge hanya mendeteksi 1,2% jam dengan PM2.5 di atas 250 µg/m³ (Bagian 6.2), sehingga jika model dipakai sebagai dasar peringatan kesehatan, kelompok rentan dapat tidak mendapat peringatan yang semestinya. Model ini karenanya tidak layak dipakai sebagai peringatan otomatis atau dasar keputusan operasional tanpa verifikasi oleh ahli dan sumber informasi lain, dan kelayakan pemakaian semacam itu belum diuji. Hasil dilaporkan apa adanya, termasuk eksplorasi yang tidak membaik dan pengecualian protokol di atas. Pemakaian alat AI selama penyusunan dideklarasikan pada Bagian 9.

## 8. Kesimpulan dan saran

### 8.1 Kesimpulan

Pada peramalan PM2.5 24 jam ke depan, Ridge menurunkan RMSE terhadap *naive forecast* sebesar 16% pada validasi (72,83 lawan 86,82 µg/m³) dan 18,0% pada data uji (72,27 lawan 88,16), serta lebih rendah di semua 12 stasiun. *Random forest* hampir setara (71,72 pada data uji), dengan selisih yang jauh di bawah simpangan baku RMSE pada kelima *fold*. Kinerja pada tiga stasiun yang tidak dipakai untuk pelatihan tidak lebih rendah daripada pada sembilan stasiun latih (perbaikan 18,7% dan 17,8%), sehingga pada ketiga stasiun itu belum terlihat penurunan akibat pergeseran distribusi. Temuan ini berlaku untuk satu periode uji sekitar 9,5 bulan dan tiga stasiun uji.

Galat terkonsentrasi pada musim dingin (RMSE 106,17 lawan 39,05 pada musim panas) dan pada puncak polusi, ketika Ridge hanya mendeteksi 1,2% jam di atas 250 µg/m³. Diagnosis kurva belajar dan eksplorasi tambahan menunjukkan bahwa galat itu lebih sesuai dengan keterbatasan informasi pada fitur daripada dengan varians tinggi atau kapasitas model yang kurang. Berbagai upaya tambahan hanya menurunkan RMSE validasi sekitar 1 µg/m³ atau kurang dan tidak mengubah model final. Keyakinan atas diagnosis ini sedang sampai tinggi, dan hubungan sebab akibat dengan cuaca masa depan belum terbukti.

### 8.2 Saran

Penelitian lanjutan dapat menguji lima gagasan yang seluruhnya belum diuji pada penelitian ini. Gagasan pertama adalah penambahan data prakiraan cuaca eksternal, misalnya arsip prakiraan numerik seperti GFS atau data reanalisis, karena cuaca pada jam target menurunkan RMSE dalam percobaan diagnostik (Bagian 6.3). Ketersediaan periodenya perlu diperiksa lebih dahulu, sebab data pada penelitian ini dimulai pada Maret 2013. Gagasan kedua adalah perluasan ke kota dan periode lain untuk menilai kemampuan generalisasi model, dan skema validasi tambahan, misalnya pembagian per musim, dapat dipakai untuk memeriksa kestabilan hasil. Selain itu, evaluasi pada horizon lain dan regresi kuantil dapat diuji untuk menurunkan prediksi yang terlalu rendah pada puncak polusi. Terakhir, pergeseran distribusi perlu dipantau apabila model dipakai pada stasiun atau periode baru.

## 9. Lampiran: deklarasi penggunaan alat AI

*[Belum diisi. Sumbernya `Laporan/Deklarasi Penggunaan AI.md`.]*

## 10. Daftar pustaka

[1] A. Garcia, E. Santa-Helena, A. De Falco, J. de Paula Ribeiro, A. Gioda, and C. R. Gioda, "Toxicological effects of fine particulate matter (PM2.5): Health risks and associated systemic injuries: Systematic review," *Water Air Soil Pollut.*, vol. 234, no. 6, Art. no. 346, 2023, doi: 10.1007/s11270-023-06278-9.

[2] T. Amnuaylojaroen and N. Parasin, "Pathogenesis of PM2.5-related disorders in different age groups: Children, adults, and the elderly," *Epigenomes*, vol. 8, no. 2, Art. no. 13, 2024, doi: 10.3390/epigenomes8020013.

[3] S. Zhou, W. Wang, L. Zhu, Q. Qiao, and Y. Kang, "Deep-learning architecture for PM2.5 concentration prediction: A review," *Environ. Sci. Ecotechnol.*, vol. 21, Art. no. 100400, 2024, doi: 10.1016/j.ese.2024.100400.

[4] B. Cui, M. Liu, S. Li, Z. Jin, Y. Zeng, and X. Lin, "Deep learning methods for atmospheric PM2.5 prediction: A comparative study of transformer and CNN-LSTM-attention," *Atmos. Pollut. Res.*, vol. 14, no. 9, Art. no. 101833, 2023, doi: 10.1016/j.apr.2023.101833.

[5] R. Zhang and N. Awang, "A novel ST-iTransformer model for spatio-temporal ambient air pollution forecasting," *J. Big Data*, vol. 12, no. 1, Art. no. 101, 2025, doi: 10.1186/s40537-025-01150-5.

[6] H. Hewamalage, K. Ackermann, and C. Bergmeir, "Forecast evaluation for data scientists: Common pitfalls and best practices," *Data Min. Knowl. Discov.*, vol. 37, no. 2, pp. 788–832, 2023, doi: 10.1007/s10618-022-00894-5.

[7] V. Hua, T. Nguyen, M.-S. Dao, H. D. Nguyen, and B. T. Nguyen, "The impact of data imputation on air quality prediction problem," *PLOS ONE*, vol. 19, no. 9, Art. no. e0306303, 2024, doi: 10.1371/journal.pone.0306303.

[8] S. Kapoor and A. Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science," *Patterns*, vol. 4, no. 9, Art. no. 100804, 2023, doi: 10.1016/j.patter.2023.100804.

[9] A. Chauhan, G. Kumar, and H. K. Shakya, "Interpretable spatio-temporal graph neural networks for air quality prediction under real-world multi-station monitoring data," *Sci. Rep.*, vol. 16, Art. no. 40038, 2026, doi: 10.1038/s41598-026-66494-1.

[10] D. Li, J. Liu, and Y. Zhao, "Prediction of multi-site PM2.5 concentrations in Beijing using CNN-Bi LSTM with CBAM," *Atmosphere*, vol. 13, no. 10, Art. no. 1719, 2022, doi: 10.3390/atmos13101719.

[11] Y. Xie and S. P. Tummala, "Machine learning for sensor analytics: A comprehensive review and benchmark of boosting algorithms in healthcare, environmental, and energy applications," *Sensors*, vol. 25, no. 23, Art. no. 7294, 2025, doi: 10.3390/s25237294.

[12] S. Chen, "Beijing Multi-Site Air Quality," UCI Machine Learning Repository, 2019, doi: 10.24432/C5RK5G.
