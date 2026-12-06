# Evaluasi Peramalan PM2.5 24 Jam ke Depan pada Stasiun Baru dengan *Time Series Cross-Validation*: Studi Kasus Beijing

**Laporan Akhir Proyek Individu Pembelajaran Mesin**

**Nama:** Muhammad Alif Qadri | **NIM:** D082261018 | **Program:** Magister Teknik Informatika, Universitas Hasanuddin | **Mata kuliah:** Pembelajaran Mesin

## 1. Abstrak

Peramalan partikulat halus PM2.5 24 jam ke depan berguna untuk membatasi paparan polusi, tetapi evaluasinya menghadapi tiga tantangan: nilai hilang pada sensor, validasi yang harus berurutan waktu, dan pergeseran distribusi antarstasiun. Penelitian ini memodelkan persoalan tersebut sebagai regresi deret waktu pada *dataset* Beijing Multi-Site Air Quality dari *UCI Machine Learning Repository* (12 stasiun, Maret 2013 sampai Februari 2017). Nilai hilang pada fitur diisi median di dalam *pipeline* pada tiap *fold*, model dipilih dengan validasi silang berurutan waktu 5 *fold* berjeda 24 jam, dan pelatihan memakai 9 stasiun. Pengujian dilakukan pada 20% periode terakhir dari 12 stasiun, termasuk 3 stasiun yang tidak dipakai untuk pelatihan. Pada validasi, RMSE (*root mean square error*, dalam µg/m³) Ridge adalah 72,83 ± 19,38 dan *naive forecast* 86,82 ± 24,70, sedangkan pada data uji masing-masing 72,27 dan 88,16, dengan Ridge lebih rendah di semua 12 stasiun. *Random forest* mencapai 71,72 pada data uji, selisih 0,55 dari Ridge, dan selisih itu jauh lebih kecil daripada simpangan baku antar-*fold* yang sekitar 19. Teknik tambahan dalam 9 kelompok menurunkan RMSE validasi paling banyak sekitar 1 µg/m³. Galat terbesar muncul pada musim dingin (RMSE 106,17 lawan 39,05 pada musim panas) dan diduga bersumber dari keterbatasan informasi pada fitur, meskipun dugaan itu belum terbukti. Temuan ini berlaku untuk satu periode uji sekitar 9,5 bulan dan 3 stasiun uji.

## 2. Pendahuluan

Partikel halus PM2.5 adalah partikulat di udara dengan diameter aerodinamis 2,5 mikrometer (µm) atau kurang. Partikulat ini dapat berasal dari sumber alami (kebakaran dan badai debu) maupun dari pembakaran bahan bakar dan proses industri [1]. Partikel tersebut dapat masuk ke saluran pernapasan dan, melalui aliran darah, mencapai sistem organ lain, sehingga pajanannya dikaitkan dengan penyakit pernapasan dan kardiovaskular, dengan anak-anak serta lansia sebagai kelompok yang lebih rentan [1], [2]. Prediksi konsentrasi PM2.5 yang akurat dipandang penting untuk melindungi kesehatan masyarakat [3], dan peramalan 24 jam ke depan memberi waktu bagi warga untuk mengatur aktivitas di luar ruangan serta bagi otoritas kesehatan lingkungan untuk menyiapkan imbauan.

Penelitian terbaru pada data stasiun pemantau Beijing memakai model berbasis *transformer*, misalnya untuk memperkirakan PM2.5 per jam dari data 24 jam sebelumnya pada 12 stasiun [4]. *Dataset* yang dipakai penelitian ini, yaitu Beijing Multi-Site Air Quality dari *UCI Machine Learning Repository* (dikelola Universitas California, Irvine), berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017) dan telah dipakai untuk peramalan 24 langkah waktu ke depan dengan model berbasis *transformer* [5]. Tinjauan atas 118 makalah, di sisi lain, menyebut bahwa belum ada standar evaluasi yang seragam [3], dan evaluasi yang keliru dapat membuat metode yang kurang baik terlihat kompetitif [6].

Kesenjangan evaluasi tersebut tampak pada tiga tantangan data. Tantangan pertama adalah nilai hilang: sensor tidak selalu merekam data, sehingga PM2.5 kosong pada 2,16% jam pengamatan di 9 stasiun pelatihan, dengan rentang kosong terpanjang 343 jam. Pengaruh pilihan imputasi (pengisian nilai kosong) terhadap prediksi kualitas udara telah dikaji [7], tetapi imputasi yang memakai nilai sesudah rentang kosong akan membocorkan informasi masa depan. Tantangan kedua menyangkut urutan waktu, karena data berurutan waktu harus dibagi dengan menjaga kronologi: kebocoran data (informasi dari masa depan ikut terpakai saat melatih model) dapat terjadi lewat pembagian maupun praproses [6], dan kebocoran semacam itu juga dilaporkan meluas pada penelitian berbasis *machine learning* sehingga menghasilkan skor yang terlalu optimistis [8]. Tantangan ketiga adalah pergeseran distribusi. Karakteristik data berbeda antarstasiun, sehingga model perlu diuji pada stasiun yang tidak dipakai untuk melatihnya.

Penelitian ini bertujuan untuk meramalkan PM2.5 pada 24 jam ke depan dengan regresi deret waktu, dan pertanyaan penelitian yang diajukan ada tiga. Pertama, seberapa besar regresi Ridge dan *random forest* dapat menurunkan RMSE (akar rata-rata kuadrat galat, dalam µg/m³) dibandingkan *naive forecast* (prediksi bahwa PM2.5 24 jam lagi sama dengan saat ini) pada evaluasi yang dirancang untuk mengurangi risiko kebocoran data. Kemudian, apakah kinerja itu menurun pada stasiun yang tidak dipakai untuk pelatihan, dan terakhir, pada kondisi apa galat terkonsentrasi serta apa penyebabnya yang paling mungkin.

Model dilatih pada 9 dari 12 stasiun dengan 80% periode awal dan dipilih dengan validasi silang berurutan waktu 5 *fold* berjeda 24 jam. Pengujian dilakukan pada 20% periode terakhir dari seluruh 12 stasiun, termasuk Dingling, Wanliu, dan Shunyi yang tidak dipakai dalam pelatihan. Penelitian ini tidak mengusulkan model baru. Kontribusinya ada tiga: desain evaluasi yang dirancang untuk mengurangi risiko kebocoran data, pelaporan hasil beserta keterbatasannya, serta analisis galat dan aspek etika. Data uji dibuka dua kali, yaitu untuk evaluasi akhir dan, sebagai pengecualian terhadap prosedur evaluasi, untuk analisis kepentingan fitur Ridge.

Pada data uji, Ridge mencapai RMSE 72,27, yaitu 18,0% lebih rendah daripada *naive forecast* (88,16) dan lebih rendah di semua 12 stasiun. Eksplorasi tambahan pada validasi menurunkan RMSE paling banyak sekitar 1 µg/m³, sementara galat terkonsentrasi pada musim dingin serta puncak polusi. Hasil ini hanya berlaku untuk satu periode uji sekitar 9,5 bulan dan 3 stasiun uji.

## 3. Tinjauan pustaka

Sejumlah penelitian pada data stasiun pemantau Beijing memakai model berbasis *transformer*. Cui dkk. [4] memakai data 24 jam sebelumnya dari 12 stasiun China Meteorological Data Network untuk memperkirakan PM2.5 per jam, dan *transformer* menghasilkan MAPE serta MSE yang lebih rendah daripada CNN-LSTM-*attention* (CNN adalah *convolutional neural network* dan LSTM adalah *long short-term memory*). Zhang dan Awang [5] meramalkan 24 langkah waktu pada *dataset* Beijing Multi-Site Air Quality dengan ST-*iTransformer*, dan RMSE serta MAE-nya masing-masing 2,57% dan 2,70% lebih rendah daripada *iTransformer*.

Dua penelitian lain pada *dataset* yang sama berfokus pada horizon yang lebih pendek. Chauhan dkk. [9] meramalkan satu langkah waktu dengan menggabungkan jaringan saraf graf, GRU (*gated recurrent unit*), dan atensi fitur, dan memperoleh RMSE 21,66 serta R² 93,23%. Li dkk. [10] memakai CNN-BiLSTM dengan CBAM (*convolutional block attention module*) dan melaporkan RMSE 18,90 (R² 0,9397) pada satu langkah, serta 37,33 (R² 0,6981) pada jam ke-13 sampai ke-18. Nilai R² adalah 1 untuk prediksi sempurna dan 0 jika tidak lebih baik daripada memakai nilai rata-rata sebagai prediksi.

Xie dan Tummala [11] bekerja pada horizon 24 jam dan membandingkan enam algoritma, yaitu CatBoost, AdaBoost, XGBoost, LightGBM (*light gradient boosting machine*), GBM (*gradient boosting machine*), dan *random forest*. RMSE-nya berkisar 97,02 sampai 99,78 dengan R² terbaik 0,078 ± 0,061 pada CatBoost, dan selisih antaralgoritma hanya sekitar 2 sampai 3%. Kelima penelitian itu memakai horizon, periode uji, stasiun, dan metrik yang berbeda, sehingga angkanya tidak dapat dibandingkan langsung. Meski begitu, galat bertambah besar seiring horizon, dan hasil pada horizon pendek tidak dapat dijadikan acuan untuk 24 jam. Temuan [11] sejalan dengan pilihan penelitian ini untuk memakai model linear yang sederhana, yaitu Ridge, dengan *naive forecast* sebagai pembanding.

Praktik praproses dan validasi pada penelitian-penelitian itu beragam. Nilai hilang diisi dengan rerata hari sebelum dan sesudahnya pada [5], dengan interpolasi linear dua arah pada [9], dan dengan rerata nilai sebelum dan sesudahnya pada [10]. Ketiganya memakai nilai yang muncul sesudah celah, dan urutan pengisian terhadap pembagian data tidak dijelaskan dengan tegas, sehingga kebocoran informasi masa depan belum dapat disingkirkan. Urutan pembagian data juga tidak dinyatakan pada [5] dan [10], dan [10] tidak memakai data validasi. Penelitian [11] memakai pembagian kronologis 70/30 serta imputasi dan penskalaan di dalam tiap *fold*, tetapi tidak melaporkan jeda antara data latih dan validasi. Baik [5] maupun [11] tidak memakai *naive forecast* sebagai pembanding, dan pada [5] RMSE hanya berbeda 2,8% antara pelatihan dengan 3 dan 12 stasiun, yang belum menjadi pengujian pada stasiun yang dikeluarkan dari pelatihan.

Di antara kelima penelitian tersebut, tidak ada yang pada horizon 24 jam menerapkan kelima unsur berikut sekaligus: jeda validasi sebesar horizon, imputasi kausal (hanya memakai nilai sebelum waktu prediksi) di dalam *pipeline*, pembanding *naive*, pengujian pada stasiun yang tidak dipakai untuk pelatihan, dan pelaporan hasil negatif. Penelitian ini memuat kelima unsur tersebut.

## 4. Data dan metodologi

### 4.1 *Dataset* dan pembagian data

Penelitian ini memakai *dataset* Beijing Multi-Site Air Quality [12], yaitu data per jam dari 12 stasiun pemantau (1 Maret 2013 sampai 28 Februari 2017) sebanyak 420.768 baris dan 18 kolom (Tabel 1), dengan PM2.5 sebagai target. Pada data latih, PM2.5 kosong pada 2,16% jam (rentang terpanjang 343 jam), dan sebarannya miring ke kanan dengan median 57 dan rata-rata 81,1 µg/m³. Nilai ekstrem itu dipertahankan karena lonjakan tersebut terjadi serempak di banyak stasiun.

**Tabel 1.** Kolom *dataset* dan persentase nilai hilang pada data latih 9 stasiun. `PM10` adalah partikulat berdiameter 10 µm atau kurang. `SO2`, `NO2`, `CO`, dan `O3` berturut-turut adalah sulfur dioksida, nitrogen dioksida, karbon monoksida, dan ozon. `wd` adalah arah angin, dan `No` adalah nomor baris.

| Kelompok | Kolom | Satuan | Hilang (%) |
|---|---|---|---|
| Target | `PM2.5` | µg/m³ | 2,16 |
| Polutan lain | `PM10`, `SO2`, `NO2`, `CO`, `O3` | µg/m³ | 1,58 sampai 5,22 |
| Cuaca | `TEMP` (suhu), `PRES` (tekanan udara), `DEWP` (titik embun), `RAIN` (curah hujan), `WSPM` (kecepatan angin) | °C, hPa, °C, mm, m/s | 0,04 |
| Arah angin | `wd` (16 arah) | tidak berlaku | 0,16 |
| Waktu dan stasiun | `year`, `month`, `day`, `hour`, `station`, `No` | tidak berlaku | tidak ada |

Pembagian data mengikuti waktu dan stasiun sekaligus, dengan aturan yang sudah ditentukan sebelum evaluasi akhir (Tabel 2, Gambar 1). Semua stasiun memakai satu batas waktu yang sama, yaitu 12 Mei 2016 pukul 19.00: 80% jam awal menjadi data latih dan 20% jam akhir (sekitar 9,5 bulan) menjadi data uji. Dari 12 stasiun, hanya 9 yang dipakai untuk melatih model, sedangkan Dingling, Wanliu, dan Shunyi baru muncul pada pengujian sebagai lokasi baru. Ketiga stasiun itu dipilih dari urutan ke-1, ke-6, dan ke-12 menurut jarak Wasserstein, yaitu ukuran perbedaan sebaran PM2.5 sebuah stasiun terhadap 11 stasiun lain, yang dihitung dari data sebelum batas waktu. Pembagian murni per stasiun dihindari karena korelasi PM2.5 antarstasiun pada jam yang sama bernilai median 0,88, sehingga informasi dapat bocor lewat waktu.

**Tabel 2.** Pembagian baris data mentah (total 420.768). Angka dalam kurung pada stasiun uji adalah jarak Wasserstein (µg/m³).

| | 80% waktu awal | 20% waktu akhir |
|---|---|---|
| 9 stasiun latih | Latih: 252.459 baris | Uji: 63.117 baris |
| 3 stasiun uji: Dingling (14,4), Wanliu (5,0), Shunyi (0,9) | Tidak dipakai: 84.153 baris | Uji: 21.039 baris |

![Diagram pembagian data menjadi latih, uji, dan tidak dipakai](../Hasil/Gambar/t2_02_pembagian_data.png)

**Gambar 1.** Pembagian data menurut stasiun dan periode.

### 4.2 Praproses dan fitur

Target yang diramalkan adalah PM2.5 pada jam *t*+24, dan 29 fitur (Tabel 3) dihitung hanya dari data sampai jam *t* pada tiap stasiun. Baris latih yang targetnya jatuh di periode uji dikeluarkan, sehingga tersisa 246.798 baris latih dan 82.151 baris uji yang tidak dipakai pada pemilihan model. Baris bertarget kosong dikeluarkan, sedangkan fitur kosong diisi median data latih dan distandardisasi (*standard scaling*). Keduanya dihitung ulang dari data latih pada tiap *fold* di dalam *pipeline*, yaitu rangkaian praproses dan model yang dijalankan bersama (Bagian 4.3).

Interpolasi tidak dipakai karena teknik itu dapat memakai nilai sesudah celah. *Forward fill* memang hanya memakai nilai sebelumnya, tetapi pengisian dengan batas 1 sampai 24 jam mengubah RMSE validasi Ridge paling banyak 0,07 dibandingkan tanpa pengisian, sedangkan simpangan baku antar-*fold* sekitar 19,6 sampai 19,8, sehingga *forward fill* tidak dipakai. Nama stasiun juga tidak dipakai sebagai fitur.

**Tabel 3.** Daftar 29 fitur. *Lag* adalah nilai beberapa jam sebelumnya, dan *rolling mean* adalah rata-rata pada jendela jam terakhir. Fitur siklik berupa pasangan sinus dan kosinus.

| Kelompok | Jumlah | Isi |
|---|---|---|
| Polutan dan cuaca jam *t* | 11 | `PM2.5`, `PM10`, `SO2`, `NO2`, `CO`, `O3`, `TEMP`, `PRES`, `DEWP`, `RAIN`, `WSPM` |
| *Lag* PM2.5 | 7 | 1, 2, 3, 6, 12, 24, 48 jam |
| *Rolling mean* PM2.5 | 3 | Jendela 6, 24, 72 jam |
| Arah angin (siklik) | 2 | `wd` |
| Kalender (siklik) | 6 | Jam, hari dalam pekan, bulan |

### 4.3 Skema validasi

Pemilihan model memakai validasi silang berurutan waktu (*time series cross-validation*) sebanyak 5 *fold* yang diberi jeda 24 jam. Tiap *fold* berupa pasangan jendela latih dan validasi pada jam unik data latih 9 stasiun, sehingga semua stasiun pada jam yang sama berada di sisi yang sama (Gambar 2). Jendela latih bertambah panjang dari *fold* ke *fold* dan selalu terletak lebih awal daripada periode validasi. Jeda 24 jam diperlukan karena targetnya adalah PM2.5 24 jam sesudahnya. Tanpa jeda itu, target baris latih terakhir akan jatuh di periode validasi, dan nilainya juga muncul sebagai fitur *lag* pada data validasi. Agar dapat dibandingkan pada baris yang sama dengan *naive forecast*, baris validasi yang PM2.5 jam *t*-nya kosong dikeluarkan pada semua model.

![Lima fold validasi berurutan waktu dan posisi data uji pada sumbu waktu](../Hasil/Gambar/t3_01_fold_validasi.png)

**Gambar 2.** Lima *fold* validasi berurutan waktu. Data uji berada sesudah semua periode validasi.

### 4.4 Model, metrik, dan protokol data uji

Tiga model dibandingkan pada penelitian ini. *Naive forecast* memprediksi PM2.5 24 jam lagi sama dengan nilai sekarang, sedangkan Ridge adalah regresi linear dengan penalti ukuran bobot (parameter penalti *α*). Nilai *α* yang dievaluasi adalah 0,1 sampai 1000, dan nilai 1000 yang terpilih. Sebagai pembanding dipakai *random forest*, yaitu 100 pohon keputusan yang hasilnya dirata-ratakan, dengan 6 konfigurasi (ukuran minimum daun 10, 50, dan 200 serta fraksi fitur per pemisahan 0,33 dan 0,6). Konfigurasi yang terpilih adalah ukuran daun 200 dengan fraksi 0,33. Rentang parameter ditentukan sebelum hasil dilihat, dan pilihan didasarkan pada RMSE rata-rata terendah pada 5 *fold*. Aturan pemilihan model juga ditentukan sebelum evaluasi akhir: jika selisih RMSE rata-rata dua model lebih kecil daripada satu simpangan baku antar-*fold*, model yang lebih sederhana dipilih. Selisih RMSE validasi Ridge dan *random forest* adalah 0,08, sedangkan simpangan bakunya sekitar 19,4, sehingga Ridge menjadi model final.

RMSE (*root mean square error*) dipakai sebagai metrik utama, yaitu akar rata-rata kuadrat selisih nilai aktual dan prediksi dalam µg/m³. Metrik ini memberi bobot lebih besar pada galat besar, dan galat besar itulah yang paling relevan ketika polusi tinggi diprediksi rendah. Sebagai pelengkap dilaporkan MAE (*mean absolute error*), yaitu rata-rata selisih mutlaknya.

Data uji dibuka dua kali. Pembukaan pertama dilakukan untuk evaluasi akhir, dengan konfigurasi model dan fitur yang sudah ditentukan sebelumnya. Pembukaan kedua merupakan pengecualian terhadap prosedur evaluasi dan hanya dipakai untuk menghitung kepentingan fitur Ridge, tanpa melatih ulang model. Statistik ringkas periode uji juga pernah dilihat sebelum evaluasi akhir, tetapi tidak dipakai untuk memilih fitur, model, atau pengaturan.

## 5. Hasil

### 5.1 Perbandingan model

Kinerja ketiga model itu pada validasi dan pada data uji dirangkum dalam Tabel 4. Pada validasi 5 *fold*, *naive forecast* menghasilkan RMSE 86,82 ± 24,70 µg/m³ dan MAE 59,39 ± 16,53 µg/m³. Ridge dan *random forest* mengungguli *naive* pada kelima *fold*, masing-masing dengan RMSE 72,83 ± 19,38 dan 72,91 ± 19,40, atau penurunan sekitar 16%. Selisih RMSE berpasangan antara keduanya rata-rata 0,08 (simpangan baku 1,15), dan *random forest* lebih baik pada 3 dari 5 *fold*. RMSE Ridge antar-*fold* berkisar 50 sampai 93 dan lebih tinggi pada *fold* musim dingin.

**Tabel 4.** Perbandingan model pada validasi (rata-rata ± simpangan baku 5 *fold*, 9 stasiun latih) dan pada data uji menurut kelompok stasiun. Satuan RMSE dan MAE adalah µg/m³. Perbaikan adalah penurunan RMSE relatif terhadap *naive*.

| Data | Model | RMSE | MAE | Perbaikan (%) |
|---|---|---|---|---|
| Validasi | *Naive forecast* | 86,82 ± 24,70 | 59,39 ± 16,53 | tidak berlaku |
| | Ridge (final) | 72,83 ± 19,38 | 54,51 ± 13,00 | 16,1 |
| | *Random forest* | 72,91 ± 19,40 | 54,38 ± 13,32 | 16,0 |
| Uji, 9 stasiun latih | *Naive forecast* | 89,66 | 58,51 | tidak berlaku |
| | Ridge (final) | 73,66 | 51,23 | 17,8 |
| | *Random forest* | 73,12 | 49,84 | 18,4 |
| Uji, 3 stasiun uji | *Naive forecast* | 83,48 | 54,83 | tidak berlaku |
| | Ridge (final) | 67,88 | 48,13 | 18,7 |
| | *Random forest* | 67,31 | 46,91 | 19,4 |
| Uji, seluruh 12 stasiun | *Naive forecast* | 88,16 | 57,59 | tidak berlaku |
| | Ridge (final) | 72,27 | 50,46 | 18,0 |
| | *Random forest* | 71,72 | 49,11 | 18,7 |

Gambar 3 menyajikan *learning curve*, yaitu RMSE latih dan validasi terhadap persentase data latih yang dipakai. Pada Ridge, RMSE validasi turun dari 74,22 dengan 50% data latih menjadi 72,83 dengan 100% data, sedangkan RMSE latihnya 66,97 pada 100% data. Untuk *random forest*, RMSE validasi pada 100% data adalah 72,91 dan RMSE latihnya 58,56.

![Learning curve RMSE latih dan validasi untuk Ridge dan random forest](../Hasil/Gambar/t6_02_learning_curve.png)

**Gambar 3.** *Learning curve* Ridge (kiri) dan *random forest* (kanan): rata-rata ± simpangan baku antar-*fold* validasi. Garis putus-putus oranye adalah RMSE validasi *naive*.

Pada data uji sebanyak 80.704 baris dari 12 stasiun, Ridge menghasilkan RMSE 72,27 µg/m³ dan MAE 50,46 µg/m³. RMSE itu 18,0% lebih rendah daripada *naive forecast* (RMSE 88,16 dan MAE 57,59 µg/m³), dan Ridge lebih rendah di semua 12 stasiun. Jika dipisah menurut kelompok stasiun, penurunan RMSE terhadap *naive* adalah 17,8% pada 9 stasiun latih dan 18,7% pada 3 stasiun uji.

*Random forest* mencapai RMSE 71,72, atau 0,55 (0,8%) lebih rendah daripada Ridge, dengan RMSE lebih kecil di 11 dari 12 stasiun dan MAE lebih kecil di 12 dari 12 stasiun. Selisih 0,55 itu jauh lebih kecil daripada simpangan baku RMSE antar-*fold* (sekitar 19), sehingga Ridge tetap menjadi model final sesuai aturan pemilihan yang ditentukan sebelum evaluasi akhir (Bagian 4.4). Hasil pada 3 stasiun uji disajikan dalam Tabel 5. Ridge lebih rendah daripada *naive* di ketiganya, dengan RMSE terendah di Dingling (58,62) dan tertinggi di Shunyi (73,02).

**Tabel 5.** RMSE dan MAE data uji pada 3 stasiun uji (µg/m³).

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

Eksplorasi tambahan dalam 9 kelompok dijalankan pada validasi saja (Tabel 6) dan tidak mengubah model final. Kelompok itu mencakup 5 perubahan fitur, model yang lebih lentur (*gradient boosting* dan jaringan saraf), teknik target, bobot sampel, dan fungsi kerugian, serta model tunggal lain dan rata-rata beberapa model (*ensemble*). *Stacking*, salah satu bentuk *ensemble*, menggabungkan prediksi beberapa model dasar dengan satu model tingkat kedua.

Perbaikan RMSE validasi terbesar adalah 0,83, yang diperoleh dari rata-rata Ridge dan *random forest* yang ditentukan sebelumnya, dan 0,98 jika jaringan saraf *multilayer perceptron* (MLP) yang dipilih dari validasi ditambahkan. Besar perbaikan itu sekitar 1%, sedangkan simpangan baku RMSE antar-*fold* sekitar 19. Pada kelompok 1 sampai 6, perbaikan terbaik adalah 0,35, yaitu pada Ridge dengan PM2.5 stasiun tetangga sebagai fitur. Sebagian besar teknik tidak menurunkan RMSE validasi, dan model yang lebih lentur memperlebar jarak antara galat latih dan validasi.

Tiga teknik memenuhi kriteria perbaikan yang ditentukan sebelumnya, yaitu selisih positif yang lebih besar daripada simpangan baku selisih berpasangan dan perbaikan pada minimal 4 dari 5 *fold*. Ketiganya adalah Ridge dengan PM2.5 stasiun tetangga, rata-rata beberapa model, dan MLP dengan horizon bantu. Karena dipilih dari validasi yang telah dipakai berulang kali dan belum diuji pada stasiun uji, ketiga teknik itu tidak dijadikan dasar untuk mengganti model final.

**Tabel 6.** Eksplorasi tambahan pada validasi 5 *fold*. RMSE validasi dalam µg/m³ (acuan: Ridge 72,83, *random forest* 72,91). RF adalah *random forest*, GRU adalah *gated recurrent unit*, TCN adalah *temporal convolutional network*, dan horizon bantu adalah keluaran tambahan pada horizon prediksi lain. Pemilihan bersarang adalah pemilihan konfigurasi pada validasi dalam di tiap *fold* luar. Nilai pada kelompok 7 sampai 9 adalah nilai terbaik atau rentang seluruh konfigurasi. Pada kelompok 8, nilai terbaik Ridge (72,22) berasal dari satu kombinasi teknik yang dipilih setelah hasil dilihat, dan karena itu bersifat optimistis.

| No. | Teknik yang dievaluasi | RMSE validasi |
|---|---|---|
| 1 | Tambahan *lag* dan *rolling mean* PM2.5 | Ridge 73,10 sampai 74,27; RF 72,81 sampai 73,31 |
| 2 | Tambahan fitur siklik dan kalender | Ridge 73,06 sampai 73,48; RF 73,11 sampai 74,28 |
| 3 | Suhu dikurangi titik embun | Ridge 72,83; RF 73,01 |
| 4 | Interaksi musim | Ridge 73,09 sampai 73,62; RF 73,09 sampai 73,98 |
| 5 | PM2.5 stasiun tetangga sebagai fitur | Ridge 72,48 sampai 72,72; RF 72,89 sampai 73,08 |
| 6 | *Gradient boosting* | LightGBM terpilih 72,89; pemilihan bersarang 74,00 sampai 74,41 |
| 7 | Jaringan saraf (terbaik tiap model) | MLP 72,66; MLP dengan horizon bantu 72,11; GRU 74,82; TCN kausal 79,47 |
| 8 | Teknik target, bobot sampel, dan kerugian | Ridge 72,22 sampai 86,65; RF 72,55 sampai 79,01 |
| 9 | Model tunggal lain dan *ensemble* | Model tunggal 72,20 sampai 84,58; rata-rata Ridge dan RF 72,00; ditambah MLP 71,86; *stacking* 72,70 |

## 6. Pembahasan

### 6.1 Diagnosis bias dan varians

*Learning curve* pada Gambar 3 mendatar. Ketika data latih digandakan, RMSE validasi Ridge turun 1,39 µg/m³ (dari 74,22 menjadi 72,83), dan jarak antara RMSE latih dan validasinya adalah 5,86 µg/m³ atau 0,08 secara relatif. Kurva yang mendatar saja belum menunjukkan bahwa model kekurangan kapasitas, sebab kurva serupa juga muncul pada horizon 1 jam, yang *skill*-nya 0,94 (Bagian 6.3).

Diagnosis ini karena itu bertumpu pada tiga temuan lain yang searah. Pertama, pada *random forest* yang lebih lentur, RMSE latih turun menjadi 58,56 dan jaraknya melebar menjadi 14,35, tetapi RMSE validasinya (72,91) tetap 0,08 lebih tinggi daripada Ridge (72,83). Kedua, tidak ada eksplorasi pada Tabel 6 yang menurunkan RMSE lebih dari 0,98 (sekitar 1%), sedangkan simpangan baku RMSE pada kelima *fold* sekitar 19, dan model yang lebih lentur seperti *gradient boosting* dan jaringan saraf memperlebar jarak antara galat latih dan validasi. Ketiga, dua keluarga model dengan sifat berbeda menghasilkan RMSE validasi yang selisihnya hanya 0,08 (72,83 dan 72,91).

Pola tersebut lebih sesuai dengan keterbatasan informasi pada fitur yang tersedia daripada dengan varians tinggi atau kapasitas model yang kurang, dan dukungan terhadap kesimpulan ini tergolong sedang sampai kuat. Kelemahannya, validasi yang sama dipakai berulang kali dan sebagian besar eksplorasi hanya mengubah satu komponen pada satu waktu.

### 6.2 Analisis galat

Pada data uji, galat terkonsentrasi di musim dingin dan pada puncak polusi. RMSE Ridge mencapai 106,17 µg/m³ pada musim dingin, sedangkan pada musim panas hanya 39,05 µg/m³. Sebanyak 10% galat terbesar menyumbang 63,8% jumlah kuadrat galat, dan 74% di antaranya terjadi pada musim dingin yang mencakup 31% data. Risiko utamanya adalah prediksi yang terlalu rendah pada polusi tinggi, sebagaimana diperlihatkan Gambar 4 yang membandingkan RMSE Ridge dan *naive* menurut rentang PM2.5 aktual.

Dari 3.660 jam dengan PM2.5 di atas 250 µg/m³, Ridge hanya memprediksi nilai di atas 250 µg/m³ pada 1,2% jam tersebut. Rata-rata prediksinya 147,2 µg/m³ sedangkan rata-rata aktualnya 349,1 µg/m³, dan RMSE-nya (222,23) lebih tinggi daripada *naive* (190,65). Pengelompokan menurut nilai aktual membuat galat pada rentang ekstrem cenderung terukur lebih besar dan lebih condong ke satu arah, karena rentang itu ditentukan oleh nilai aktual. Gambar 4 karena itu lebih tepat dibaca sebagai petunjuk arah galat daripada sebagai ukuran risiko yang sebenarnya.

![RMSE data uji menurut rentang PM2.5 aktual untuk Ridge dan naive forecast](../Hasil/Gambar/t7_03_rmse_menurut_rentang.png)

**Gambar 4.** RMSE data uji Ridge dan *naive* menurut rentang PM2.5 aktual (µg/m³).

Antarstasiun, Ridge lebih rendah daripada *naive* di semua 12 stasiun. Penurunan RMSE terhadap *naive* pada 3 stasiun uji (18,7%) lebih besar 0,9 poin persentase daripada pada 9 stasiun latih (17,8%), sehingga pada ketiga stasiun yang dipilih belum terlihat penurunan kinerja akibat pergeseran distribusi. RMSE Ridge pada 3 stasiun uji berkisar 58,62 (Dingling) sampai 73,02 (Shunyi) (Tabel 5). Kesimpulan ini terbatas pada 3 stasiun uji dan satu periode uji yang tidak mencakup Maret sampai awal Mei.

### 6.3 Keterbatasan informasi pada horizon 24 jam

Pada horizon yang makin panjang, kemampuan fitur dasar untuk menjelaskan variasi PM2.5 menurun dengan cepat. Tabel 7 menunjukkan penurunan *skill* Ridge, yaitu fraksi varians yang dijelaskan relatif terhadap prediksi konstan berupa rata-rata data latih. *Skill* itu turun dari 0,94 pada horizon 1 jam menjadi 0,20 pada 24 jam dan 0,05 pada 48 jam.

Untuk menguji apakah informasi cuaca masa depan berperan, Ridge dilatih ulang dengan tambahan cuaca aktual pada jam target (*t*+*h*). Pada horizon 24 jam, RMSE turun dari 72,83 menjadi 60,36 (17,1%) pada kelima *fold*, dan penurunan itu hampir seluruhnya berasal dari suhu, titik embun, dan tekanan udara. Besar penurunan tersebut bertambah seiring horizon, dari 0,09 pada horizon 1 jam menjadi 14,85 pada 48 jam.

**Tabel 7.** Ridge dengan fitur dasar dan dengan tambahan cuaca aktual pada jam *t*+*h*, hanya pada validasi (µg/m³). Cuaca aktual tidak tersedia saat prediksi dibuat, sehingga tabel ini merupakan analisis diagnostik, bukan model yang dapat dipakai.

| Horizon (jam) | *Skill* terhadap prediksi konstan | RMSE fitur dasar | RMSE + cuaca aktual *t*+*h* | Penurunan |
|---|---|---|---|---|
| 1 | 0,94 | 19,42 | 19,33 | 0,09 |
| 3 | 0,79 | 36,79 | 35,46 | 1,33 |
| 6 | 0,61 | 50,36 | 46,23 | 4,13 |
| 12 | 0,39 | 63,48 | 54,87 | 8,61 |
| 24 | 0,20 | 72,83 | 60,36 | 12,47 |
| 48 | 0,05 | 79,38 | 64,53 | 14,85 |

Penurunan itu kemungkinan terlalu optimistis, sebab cuaca pada jam yang sama berpasangan langsung dengan PM2.5 jam itu, sedangkan prakiraan cuaca yang nyata mengandung galat. Analisis ini juga hanya dijalankan pada validasi, dengan konfigurasi yang tidak disetel ulang untuk horizon lain dan 1 nilai *random seed*. Hasilnya mendukung dugaan bahwa batas kinerja pada 24 jam terutama berasal dari cuaca yang belum diketahui saat prediksi dibuat, tetapi hubungan sebab akibatnya tidak terbukti. Dugaan tersebut sejalan secara umum dengan [10] dan [11], yang melaporkan galat naik seiring horizon dan selisih antaralgoritma sekitar 2 sampai 3% pada 24 jam. Pengaruh prakiraan cuaca eksternal terhadap galat pada horizon 24 jam belum diuji dan menjadi arah penelitian lanjutan.

## 7. Etika dan keterbatasan

### 7.1 Keterbatasan

*Dataset* yang dipakai hanya satu dan berasal dari satu kota, yaitu 12 stasiun di Beijing pada Maret 2013 sampai Februari 2017, sehingga hasilnya belum dapat digeneralisasi ke kota atau periode lain. Fitur hanya mencakup data sampai jam *t* tanpa prakiraan cuaca, dan kinerja pada horizon 24 jam dibatasi oleh informasi itu (Bagian 6.3). Stasiun uji berjumlah 3 sehingga tidak dapat mewakili stasiun lain secara umum. Periode uji sekitar 9,5 bulan dan tidak mencakup Maret sampai awal Mei, sedangkan validasi memakai satu skema, yaitu 5 *fold* berurutan dengan jeda 24 jam. Galat terbesar muncul pada musim dingin dan polusi tinggi, tempat model cenderung memprediksi terlalu rendah (Bagian 6.2).

Nilai *α* Ridge yang terpilih (1000) berada di tepi rentang yang dievaluasi (0,1 sampai 1000). Pada pemeriksaan sensitivitas dengan fitur dasar, *α* 10000 menghasilkan RMSE validasi 72,52 (selisih 0,31 dari 72,83) dan *α* 100000 menghasilkan 72,91, tetapi konfigurasi akhir tidak diubah. Data uji dibuka dua kali. Pembukaan kedua, untuk menghitung kepentingan fitur Ridge, dilakukan tanpa melatih ulang model dan tanpa dipakai untuk memilih fitur atau pengaturan. Statistik ringkas periode uji juga pernah dilihat sebelum evaluasi akhir, tanpa dipakai untuk memilih fitur, model, atau pengaturan.

### 7.2 Eksplorasi untuk menurunkan galat

Karena *learning curve* mendatar pada galat yang tinggi, 9 kelompok teknik dievaluasi untuk menurunkan galat (Tabel 6), seluruhnya pada data validasi dan tanpa membuka kembali data uji. Hasilnya tidak mengubah kesimpulan: RMSE validasi turun paling banyak sekitar 1 µg/m³, atau sekitar 1%, sedangkan simpangan baku antar-*fold* sekitar 19. Dari 50 perbandingan teknik target, bobot, dan kerugian, tidak ada yang memenuhi kriteria perbaikan pada Bagian 5.2, dan 3 teknik yang memenuhi kriteria itu belum diuji pada stasiun uji. Teknik yang menaikkan kapasitas model juga memperlebar jarak antara galat latih dan validasi. Model final karena itu tetap Ridge, tanpa penyetelan ulang berdasarkan skor uji. Arah yang paling mungkin menurunkan galat lebih lanjut adalah penambahan prakiraan cuaca eksternal (Bagian 6.3), yang belum diuji.

### 7.3 Etika

Data berasal dari *UCI Machine Learning Repository* [12] dengan lisensi *Creative Commons Attribution* 4.0 (CC BY 4.0), dan isinya berupa pengukuran polutan serta cuaca per stasiun tanpa data pribadi. Model memakai 29 fitur tanpa nama stasiun, koordinat, atau atribut demografi. Risiko yang paling relevan adalah prediksi yang terlalu rendah saat polusi tinggi: Ridge memprediksi nilai di atas 250 µg/m³ hanya pada 1,2% jam dengan PM2.5 aktual di atas ambang itu (Bagian 6.2). Jika model dipakai sebagai dasar peringatan kesehatan, kelompok rentan dapat tidak mendapat peringatan yang semestinya. Karena itu, model ini tidak layak dipakai sebagai peringatan otomatis atau dasar keputusan operasional tanpa verifikasi oleh ahli dan sumber informasi lain, dan kelayakan pemakaian semacam itu belum diuji. Hasil eksplorasi yang tidak menurunkan RMSE dan pengecualian pada prosedur data uji dilaporkan pada Bagian 5.2 dan 7.1, sedangkan pemakaian alat AI selama penyusunan dideklarasikan pada Bagian 9.

## 8. Kesimpulan dan saran

### 8.1 Kesimpulan

Pada peramalan PM2.5 24 jam ke depan, Ridge menurunkan RMSE terhadap *naive forecast* sebesar 16% pada validasi (72,83 lawan 86,82 µg/m³) dan 18,0% pada data uji (72,27 lawan 88,16), serta lebih rendah di semua 12 stasiun. *Random forest* mencapai RMSE 71,72 pada data uji, selisih 0,55 dari Ridge, sedangkan simpangan baku RMSE antar-*fold* sekitar 19. Pada 3 stasiun yang tidak dipakai untuk pelatihan, penurunan RMSE terhadap *naive* adalah 18,7%, dibandingkan 17,8% pada 9 stasiun latih, sehingga pada ketiga stasiun itu belum terlihat penurunan akibat pergeseran distribusi. Hasil tersebut berlaku untuk satu periode uji sekitar 9,5 bulan dan 3 stasiun uji.

Galat terkonsentrasi pada musim dingin (RMSE 106,17 lawan 39,05 pada musim panas) dan pada puncak polusi, ketika Ridge hanya memprediksi nilai di atas 250 µg/m³ pada 1,2% jam dengan PM2.5 aktual di atas ambang itu. Diagnosis dari *learning curve* dan eksplorasi tambahan menunjukkan bahwa galat tersebut lebih sesuai dengan keterbatasan informasi pada fitur daripada dengan varians tinggi atau kapasitas model yang kurang. Teknik tambahan pada validasi menurunkan RMSE paling banyak sekitar 1 µg/m³ dan tidak mengubah model final. Dukungan terhadap diagnosis ini tergolong sedang sampai kuat, tetapi hubungan sebab akibat dengan cuaca masa depan belum terbukti.

### 8.2 Saran

Penelitian lanjutan dapat menempuh empat arah yang belum dikerjakan di sini. Arah pertama adalah menambahkan data prakiraan cuaca eksternal, misalnya arsip prakiraan numerik seperti *Global Forecast System* (GFS) atau data reanalisis, sebagai fitur, karena cuaca pada jam target menurunkan RMSE dalam analisis diagnostik (Bagian 6.3). Ketersediaan periodenya perlu diperiksa lebih dahulu, sebab data pada penelitian ini dimulai pada Maret 2013. Arah kedua adalah memperluas penelitian ke kota dan periode lain untuk menilai generalisasi model, dengan skema validasi tambahan seperti pembagian per musim untuk memeriksa kestabilan hasil. Arah ketiga adalah mengevaluasi horizon lain dan regresi kuantil untuk mengurangi prediksi yang terlalu rendah pada puncak polusi. Arah keempat adalah memantau pergeseran distribusi jika model dipakai pada stasiun atau periode baru.

## 9. Lampiran: deklarasi penggunaan alat AI

Penggunaan alat AI selama penyusunan penelitian ini dideklarasikan pada [Deklarasi Penggunaan AI](https://github.com/LippyyDev/Tugas-Machine-Learning-PM25-Beijing/blob/main/Laporan/Deklarasi%20Penggunaan%20AI.md).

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
