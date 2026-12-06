# Peramalan PM2.5 Beijing 24 Jam ke Depan

**Laporan Akhir Proyek Individu Pembelajaran Mesin**

**Nama:** Muhammad Alif Qadri | **NIM:** D082261018 | **Program:** Magister Teknik Informatika, Universitas Hasanuddin | **Mata kuliah:** Pembelajaran Mesin

> **Status berkas:** draf bertahap. Bagian 1 (Abstrak), 2 (Pendahuluan), 3 (Tinjauan pustaka), dan 4 (Data dan metodologi) sudah ditulis. Bagian 5 sampai 9 baru kerangka judul dan ditandai belum diisi. Bagian 10 (Daftar pustaka) sudah memuat rujukan yang dikutip dan diletakkan paling akhir atas permintaan penulis.

## 1. Abstrak

Peramalan konsentrasi PM2.5 untuk 24 jam ke depan berguna bagi pembatasan paparan polusi udara. Evaluasinya menghadapi tiga tantangan, yaitu nilai hilang pada sensor, validasi berurutan waktu, dan pergeseran distribusi antarstasiun. Penelitian ini mengkaji peramalan tersebut sebagai tugas regresi deret waktu pada *dataset* Beijing Multi-Site Air Quality (UCI), yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017). Nilai hilang pada fitur diisi median di dalam *pipeline* pada setiap *fold*, model dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, dan pelatihan memakai 9 stasiun. Pengujian dilakukan pada 20% periode terakhir dari seluruh 12 stasiun, termasuk 3 stasiun yang tidak dipakai dalam pelatihan. Pada validasi, RMSE Ridge adalah 72,83 ± 19,38 µg/m³ dan *naive forecast* 86,82 ± 24,70. Pada data uji, RMSE Ridge 72,27 dan *naive* 88,16, dengan Ridge lebih rendah di semua 12 stasiun. *Random forest* mencapai 71,72, selisih kecil yang jauh di bawah simpangan baku antar-*fold*. Enam skenario perbaikan model tidak menurunkan galat secara bermakna, sehingga galat diduga bersumber dari keterbatasan informasi pada fitur, meskipun dugaan ini belum terbukti. Galat terbesar muncul pada musim dingin (RMSE 106,2 lawan 39,0 pada musim panas). Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji.

## 2. Pendahuluan

Partikel halus PM2.5 adalah partikulat di udara dengan diameter aerodinamis 2,5 mikrometer (µm) atau kurang, yang berasal dari sumber alami seperti kebakaran dan badai debu maupun dari pembakaran bahan bakar dan proses industri [1]. Partikel ini dapat masuk ke saluran pernapasan dan, melalui aliran darah, mencapai sistem organ lain, sehingga pajanannya dikaitkan dengan penyakit pernapasan dan kardiovaskular, dengan anak-anak serta lansia sebagai kelompok yang lebih rentan [1], [2]. Karena itu, prediksi konsentrasi PM2.5 yang akurat dipandang penting untuk melindungi kesehatan masyarakat [3]. Peramalan 24 jam ke depan memberi waktu bagi warga untuk mengatur aktivitas di luar ruangan serta bagi otoritas kesehatan lingkungan untuk menyiapkan imbauan. Penelitian terbaru pada data stasiun pemantau Beijing memakai model berbasis *transformer*, misalnya untuk memperkirakan PM2.5 per jam dari data 24 jam sebelumnya pada 12 stasiun [4]. Penelitian ini memakai *dataset* Beijing Multi-Site Air Quality dari UCI, yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017) dan telah dipakai untuk peramalan 24 langkah waktu ke depan dengan model berbasis *transformer* [5]. Namun, tinjauan atas 118 makalah menyebut belum adanya standar evaluasi yang seragam [3], padahal evaluasi yang keliru dapat membuat metode yang kurang baik tampak kompetitif [6]. Kesenjangan itu tampak pada tiga tantangan data. Pertama, sensor tidak selalu merekam data, sehingga PM2.5 kosong pada 2,16% jam pengamatan di 9 stasiun pelatihan, dengan rentang kosong terpanjang 343 jam. Pengaruh pilihan imputasi (pengisian nilai kosong) terhadap prediksi kualitas udara telah dikaji [7], tetapi imputasi yang memakai nilai sesudah rentang kosong akan membocorkan informasi masa depan. Kedua, data berurutan waktu harus dibagi dengan menjaga kronologi, karena kebocoran data (informasi dari masa depan ikut terpakai saat melatih model) dapat terjadi lewat pembagian maupun praproses [6]. Kebocoran data juga meluas pada penelitian berbasis *machine learning* dan menghasilkan skor yang terlalu optimistis [8]. Ketiga, karakteristik data berbeda antarstasiun (pergeseran distribusi), sehingga model perlu diuji pada stasiun yang tidak dipakai untuk melatihnya.

Penelitian ini bertujuan meramalkan PM2.5 pada 24 jam ke depan dengan regresi deret waktu. Pertanyaan yang dijawab mencakup seberapa besar regresi Ridge dan *random forest* dapat menurunkan RMSE (akar rerata kuadrat galat, dalam µg/m³) dibandingkan *naive forecast* (tebakan bahwa PM2.5 24 jam lagi sama dengan PM2.5 saat ini) dalam evaluasi yang bebas kebocoran, apakah kinerjanya menurun pada stasiun yang tidak dipakai untuk pelatihan, dan di mana galat menumpuk beserta penyebabnya yang paling mungkin. Model dilatih pada 9 dari 12 stasiun dengan 80% periode awal, dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, lalu diuji satu kali pada 20% periode terakhir dari seluruh 12 stasiun, termasuk Dingling, Wanliu, dan Shunyi yang tidak dipakai dalam pelatihan. Penelitian ini tidak mengusulkan model baru dan tidak mengklaim skor terbaik, sehingga kontribusinya terletak pada tiga hal: desain evaluasi bebas kebocoran, pelaporan hasil secara terbuka beserta keterbatasannya, serta analisis kesalahan dan aspek etika. Ridge mencapai RMSE 72,27 pada data uji, 18,0% lebih baik daripada *naive* (88,16) dan lebih baik di semua 12 stasiun. Enam skenario perbaikan model tidak menurunkan galat secara bermakna, dan galat menumpuk pada musim dingin serta puncak polusi. Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji. Data uji dipakai satu kali untuk evaluasi akhir, dan satu penggunaan tambahan terbatas pada analisis kepentingan fitur sebagai pengecualian yang dicatat.

## 3. Tinjauan pustaka

Sejumlah penelitian pada data stasiun pemantau Beijing memakai model berbasis *transformer*. Cui dkk. [4] memperkirakan PM2.5 per jam dari data 24 jam sebelumnya pada 12 stasiun dari China Meteorological Data Network. Mereka membandingkan *transformer* dengan CNN-LSTM-*attention* memakai MAPE (persentase galat rata-rata) dan MSE (rerata kuadrat galat), dan hasilnya menunjukkan bahwa *transformer* menghasilkan galat yang lebih rendah. Zhang dan Awang [5] memakai *dataset* Beijing Multi-Site Air Quality dari UCI untuk meramalkan 24 langkah waktu dari 96 langkah sebelumnya dengan ST-*iTransformer*. RMSE (akar rerata kuadrat galat) model ini 2,57% dan MAE (rerata galat absolut)-nya 2,70% lebih rendah daripada *iTransformer*.

Penelitian lain pada *dataset* yang sama berfokus pada horizon yang lebih pendek. Chauhan dkk. [9] menggabungkan jaringan saraf graf, yaitu model yang menghubungkan stasiun berdasarkan jarak Haversine 30 km, dengan GRU dan atensi fitur. Model itu meramalkan satu langkah waktu dari 12 langkah sebelumnya, dan pada data uji dilaporkan R² 93,23%, RMSE 21,66, serta MAE 12,08. Li dkk. [10] memakai CNN-BiLSTM dengan CBAM untuk horizon 1 sampai 12 jam dan 13 sampai 48 jam. RMSE-nya 18,90 pada satu langkah (R² 0,9397) dan 37,33 pada jam ke-13 sampai ke-18 (R² 0,6981). R² adalah koefisien determinasi, yang bernilai 1 jika prediksi sempurna dan 0 jika tidak lebih baik daripada menebak nilai rerata.

Xie dan Tummala [11] mengambil arah yang berbeda dengan membandingkan enam algoritma pada peramalan 24 jam ke depan, yaitu CatBoost, AdaBoost, XGBoost, LightGBM, GBM, dan *random forest*. RMSE terbaiknya 97,02 ± 12,15 pada CatBoost dengan R² 0,078 ± 0,061, sedangkan algoritma lain berada pada 97,24 sampai 99,78. Selisih antaralgoritma hanya sekitar 2 sampai 3%, dan nilai R² yang kecil berarti model terbaik pun hanya sedikit lebih baik daripada menebak rerata.

Angka dari penelitian-penelitian itu berasal dari horizon, periode uji, stasiun, dan metrik yang berbeda, sehingga tidak dapat dibandingkan langsung. Arahnya tetap dapat dibaca: galat naik tajam ketika horizon bertambah, sehingga hasil pada satu langkah waktu tidak dapat dijadikan acuan untuk horizon 24 jam. Hanya [5] dan [11] yang berada pada horizon 24 langkah, dan hanya [11] yang melaporkan R² pada horizon itu. Pola ini sejalan dengan pilihan penelitian ini untuk memakai model linear yang sederhana, yaitu Ridge, dengan *naive forecast* sebagai pembanding.

Penanganan nilai hilang berbeda pada tiap penelitian. Zhang dan Awang [5] mengisi nilai hilang (kurang dari 0,5% data) dengan rerata hari sebelum dan sesudahnya. Chauhan dkk. [9] memakai interpolasi linear dua arah sebelum data disusun menjadi sekuens, dan Li dkk. [10] mengisinya dengan rerata nilai sebelum dan sesudahnya. Ketiga cara itu memakai nilai yang muncul sesudah celah, padahal urutan pengisian terhadap pembagian data tidak dijelaskan dengan tegas. Karena itu, kemungkinan kebocoran informasi masa depan belum dapat disingkirkan. Xie dan Tummala [11] melakukan imputasi dan penskalaan di dalam setiap *fold*, dan pada tahap kendali mutu mereka menyisihkan celah lebih dari 3 jam serta nilai di atas 500.

Perbedaan antarstasiun hanya disinggung secara tidak langsung. Pada [5], model dilatih dengan 3, 6, 9, dan 12 stasiun, dan RMSE-nya hanya berbeda 2,8% antara 3 dan 12 stasiun. Hasil itu dapat dibaca sebagai petunjuk bahwa tambahan stasiun hanya memberi sedikit informasi baru, tetapi belum menjadi pengujian pada stasiun yang dikeluarkan dari pelatihan.

Rancangan validasi juga beragam. Urutan pembagian data tidak dinyatakan pada [5] dan [10], dan [10] tidak memakai set validasi. Penelitian [9] memakai pembagian 80/20 dengan set validasi, tetapi tidak melaporkan uji signifikansi. Xie dan Tummala [11] memakai pembagian kronologis 70/30 dan validasi silang deret waktu lima *fold* untuk penyetelan, dan temuan mereka bahwa validasi silang acak menaikkan skor secara berlebihan sejalan dengan peringatan kebocoran data pada [6] dan [8]. Penelitian [11] tidak melaporkan jeda antara data latih dan validasi. Baik [5] maupun [11] juga tidak memakai *naive forecast* sebagai pembanding, padahal keduanya meramalkan 24 langkah.

Di antara penelitian tersebut, belum ada yang pada horizon 24 jam sekaligus memakai jeda validasi sebesar horizon, imputasi kausal (hanya memakai nilai sebelum waktu prediksi) di dalam *pipeline*, pembanding *naive*, pengujian pada stasiun yang tidak dipakai untuk pelatihan, dan pelaporan hasil negatif. Penelitian ini mengisi celah tersebut.

## 4. Data dan metodologi

### 4.1 Dataset

Penelitian ini memakai *dataset* Beijing Multi-Site Air Quality dari UCI Machine Learning Repository [12]. Isinya data per jam dari 12 stasiun pemantau di Beijing, dari 1 Maret 2013 pukul 00.00 sampai 28 Februari 2017 pukul 23.00. Setiap stasiun memiliki 35.064 baris tanpa jam yang terlewat dan tanpa duplikat waktu, sehingga totalnya 420.768 baris dengan 18 kolom. Target penelitian adalah PM2.5, dan sebelas kolom lain berupa polutan serta cuaca (Tabel 1). Nilai yang kosong ditulis `NA` pada berkas asli.

**Tabel 1.** Kolom pada *dataset* dan persentase nilai hilang pada data latih 9 stasiun. Sumber: `Data/Data Mentah/README.md` dan `Hasil/Tabel/t2_tabel_nilai_hilang.csv`.

| Kolom | Arti | Satuan | Nilai hilang (%) |
|---|---|---|---|
| `PM2.5` | Partikel halus, **target** | µg/m³ | 2,16 |
| `PM10` | Partikel kasar | µg/m³ | 1,58 |
| `SO2`, `NO2`, `O3` | Gas polutan | µg/m³ | 2,12; 2,80; 2,88 |
| `CO` | Karbon monoksida | µg/m³ | 5,22 |
| `TEMP` | Suhu udara | °C | 0,04 |
| `PRES` | Tekanan udara | hPa | 0,04 |
| `DEWP` | Suhu titik embun | °C | 0,04 |
| `RAIN` | Curah hujan | mm | 0,04 |
| `WSPM` | Kecepatan angin | m/s | 0,04 |
| `wd` | Arah angin (16 arah mata angin) | - | 0,16 |
| `year`, `month`, `day`, `hour`, `station`, `No` | Waktu, nama stasiun, dan nomor baris | - | tidak ada |

Sebaran PM2.5 pada data latih miring ke kanan (Gambar 1). Mediannya 57 dan rata-ratanya 81,1, dengan *skewness* 1,95. Artinya, sebagian kecil jam bernilai sangat tinggi, dan galat pada jam seperti itu akan mendominasi RMSE. Pada data latih terdapat 531 jam-stasiun di atas 500 µg/m³ dan satu bernilai tepat 999. Nilai ekstrem itu tetap dipakai karena lonjakan tersebut terjadi serempak di banyak stasiun: pada 17 jam dengan PM2.5 di atas 700 di suatu stasiun, median 7 dari 9 stasiun ikut di atas 300.

![Sebaran PM2.5 per jam pada data latih 9 stasiun, dengan median 57 dan rata-rata 81](../Hasil/Gambar/t2_04_sebaran_pm25.png)

**Gambar 1.** Sebaran PM2.5 per jam pada data latih 9 stasiun.

PM2.5 kosong pada 2,16% jam data latih, tersebar dalam 1.730 rentang kosong berturut-turut (Gambar 2). Median rentang itu 1 jam dan yang terpanjang 343 jam. Rentang sampai 3 jam mencakup 87% dari seluruh rentang, tetapi hanya 39% dari jam yang hilang, sedangkan 22 rentang lebih panjang dari 24 jam.

![Jumlah kejadian PM2.5 kosong berturut-turut menurut lamanya](../Hasil/Gambar/t2_06_lama_nilai_hilang.png)

**Gambar 2.** Lama PM2.5 kosong berturut-turut pada data latih 9 stasiun.

### 4.2 Pembagian data dan stasiun uji

Data dibagi menurut waktu dan menurut stasiun, dengan aturan yang ditetapkan sebelum data uji dibuka. Secara waktu, satu stempel waktu batas berlaku untuk semua stasiun: 80% jam awal menjadi periode latih, dan 20% jam akhir (mulai 12 Mei 2016 pukul 19.00, sekitar 9,5 bulan) menjadi periode uji. Secara stasiun, 9 dari 12 stasiun dipakai untuk melatih model dan 3 stasiun lain hanya muncul pada pengujian. Tiga stasiun itu, yaitu Dingling, Wanliu, dan Shunyi, menguji kemampuan model pada lokasi yang belum pernah dilihatnya. Data 80% awal ketiga stasiun itu sengaja tidak dipakai agar model belum mengenal stasiun tersebut sebelum diuji.

Pembagian murni per stasiun pada seluruh periode tidak dipilih karena jam yang sama akan muncul di data latih dan data uji, dan korelasi PM2.5 antarstasiun pada jam yang sama bernilai median 0,88. Dengan korelasi setinggi itu, informasi dapat bocor lewat waktu. Besar kebocorannya belum diukur.

Stasiun uji dipilih dengan aturan yang ditetapkan sebelum data uji dibuka. Setiap stasiun diurutkan menurut jarak Wasserstein terhadap gabungan 11 stasiun lain, yaitu ukuran seberapa jauh sebaran nilai PM2.5 kedua kelompok (dalam µg/m³, makin besar makin berbeda), dan hanya data sebelum batas waktu yang dipakai. Stasiun urutan ke-1, ke-6, dan ke-12 menjadi stasiun uji: Dingling (14,4, paling berbeda), Wanliu (5,0, sedang), dan Shunyi (0,9, paling mirip) (Gambar 3).

![Jarak Wasserstein PM2.5 tiap stasiun terhadap 11 stasiun lain, dengan tiga stasiun uji diberi warna](../Hasil/Gambar/t2_03_jarak_stasiun_uji.png)

**Gambar 3.** Jarak Wasserstein PM2.5 tiap stasiun terhadap 11 stasiun lain. Warna oranye menandai stasiun uji.

**Tabel 2.** Pembagian baris menurut stasiun dan periode (baris data mentah, total 420.768). Sumber: `Hasil/Gambar/t2_02_pembagian_data.png` dan *notebook* utama.

| | 80% waktu awal | 20% waktu akhir |
|---|---|---|
| 9 stasiun latih | Latih: 252.459 baris (60%) | Uji: 63.117 baris (15%) |
| 3 stasiun uji | Tidak dipakai: 84.153 baris (20%) | Uji: 21.039 baris (5%) |

Setelah baris yang targetnya kosong atau jatuh di periode uji dibuang, tersisa 246.798 baris latih. Baris uji yang disimpan berjumlah 82.151, terdiri atas 61.686 dari stasiun latih dan 20.465 dari stasiun uji.

![Diagram pembagian data menjadi latih, uji, dan tidak dipakai](../Hasil/Gambar/t2_02_pembagian_data.png)

**Gambar 4.** Pembagian data menurut stasiun dan periode. Luas kotak sebanding dengan jumlah baris, dan nilai PM2.5 data uji tidak dibuka.

### 4.3 Praproses dan rekayasa fitur

Praproses berjalan dalam lima langkah (Gambar 5). Eksplorasi data itu hanya memakai data latih 9 stasiun, sedangkan data uji disisihkan lebih dulu dan tidak dibuka.

![Alur praproses dari data mentah sampai tabel latih dan uji](../Hasil/Gambar/t2_07_alur_praproses.png)

**Gambar 5.** Alur praproses.

Target adalah PM2.5 pada jam t+24, dan fitur hanya dihitung dari data sampai jam t pada tiap stasiun. Penelitian ini memakai 29 fitur dalam lima kelompok (Tabel 3). *Lag* adalah nilai PM2.5 beberapa jam sebelumnya, dan *rolling mean* adalah rata-rata PM2.5 pada jendela jam terakhir. Jam, hari dalam pekan, bulan, dan arah angin diubah menjadi pasangan sinus dan kosinus agar bersifat siklik (misalnya jam 23 berdekatan dengan jam 0). Nama stasiun tidak dipakai sebagai fitur, dan pemeriksaan otomatis memastikan bahwa nilai fitur sampai suatu waktu identik, dengan atau tanpa data sesudahnya.

**Tabel 3.** Daftar 29 fitur menurut kelompok. Sumber: *notebook* utama (fungsi `buat_fitur`).

| Kelompok | Jumlah | Isi |
|---|---|---|
| Polutan dan cuaca jam t | 11 | `PM2.5`, `PM10`, `SO2`, `NO2`, `CO`, `O3`, `TEMP`, `PRES`, `DEWP`, `RAIN`, `WSPM` |
| *Lag* PM2.5 | 7 | 1, 2, 3, 6, 12, 24, dan 48 jam sebelumnya |
| *Rolling mean* PM2.5 | 3 | Jendela 6, 24, dan 72 jam |
| Arah angin | 2 | Sinus dan kosinus `wd` |
| Kalender | 6 | Sinus dan kosinus jam, hari dalam pekan, dan bulan |

Nilai hilang ditangani tanpa melihat masa depan: baris yang targetnya kosong dibuang, dan fitur yang kosong diisi median data latih di dalam *pipeline* yang pengisinya dihitung ulang pada tiap *fold*. *Forward fill* dan interpolasi tidak dipakai, sebab interpolasi memakai nilai sesudah rentang kosong, dan perbandingan pengisian 0, 1, 3, 6, 12, dan 24 jam pada validasi Ridge menghasilkan RMSE rata-rata 73,16 sampai 73,23, selisih terbesar dari tanpa pengisian hanya 0,07, jauh di bawah simpangan baku antar *fold* sekitar 19,6 sampai 19,8. Fitur kemudian distandardisasi dengan `StandardScaler` yang juga hanya belajar dari data latih pada tiap *fold*.

### 4.4 Skema validasi

Pemilihan model dan *tuning* memakai `TimeSeriesSplit` dengan lima *fold* dan jeda (`gap`) 24 jam pada jam-jam unik data latih 9 stasiun. Memakai jam unik membuat semua stasiun pada jam yang sama berada di sisi yang sama. Pada setiap *fold*, jendela latih melebar dan selalu lebih awal daripada periode validasinya (Tabel 4, Gambar 6). Jeda 24 jam diperlukan karena target sebuah baris adalah PM2.5 24 jam sesudahnya. Tanpa jeda, target baris latih terakhir jatuh di periode validasi, padahal nilai yang sama muncul sebagai fitur *lag* di data validasi.

**Tabel 4.** Periode validasi lima *fold*. Sumber: `Laporan/Ringkasan Hasil Per Tahapan.md` (Tahap 3).

| *Fold* | Periode validasi | Musim dominan |
|---|---|---|
| 1 | 11 Sep 2013 sampai 25 Mar 2014 | dingin |
| 2 | 25 Mar 2014 sampai 5 Okt 2014 | hangat |
| 3 | 5 Okt 2014 sampai 18 Apr 2015 | dingin |
| 4 | 18 Apr 2015 sampai 30 Okt 2015 | hangat |
| 5 | 30 Okt 2015 sampai 11 Mei 2016 | dingin |

![Lima fold TimeSeriesSplit dan posisi data uji pada sumbu waktu](../Hasil/Gambar/t3_01_fold_validasi.png)

**Gambar 6.** Lima *fold* validasi berurutan waktu. Data uji berada sesudah semua periode validasi.

Setiap *fold* diperiksa secara otomatis agar target baris latih terakhir jatuh sebelum validasi dimulai dan tidak ada jam yang dipakai bersama. Baris validasi yang PM2.5 jam t-nya kosong (3.625 dari 205.459) dibuang pada semua model agar dibandingkan pada baris yang sama dengan *naive forecast*. Kandidat dinilai dengan RMSE rata-rata lima *fold*, dan *grid* pengaturan ditulis sebelum hasilnya dilihat serta tidak diperluas sesudahnya.

### 4.5 Model, metrik, dan protokol data uji

Penelitian ini membandingkan tiga model (Tabel 5). *Naive forecast* menebak PM2.5 24 jam lagi sama dengan nilai sekarang, dan menjadi patokan yang harus dikalahkan. Ridge adalah regresi linear yang menjumlahkan fitur berbobot sambil menahan agar bobot tidak terlalu besar, dengan kekuatan penahan diatur oleh `alpha`. *Random forest* adalah kumpulan pohon keputusan yang dilatih pada sampel dan subset fitur acak, lalu hasilnya dirata-ratakan, sehingga dapat menangkap pola nonlinear. Ridge ditetapkan sebagai model final karena lebih sederhana, dengan aturan yang ditulis sebelum data uji dibuka. *Random forest* berperan sebagai pembanding.

**Tabel 5.** Model dan pengaturannya. Praproses (median dan `StandardScaler`) sama untuk semua model berparameter. Sumber: *notebook* utama (Tahap 5 dan 6).

| Model | Peran | Pengaturan yang dicoba | Terpilih |
|---|---|---|---|
| *Naive forecast* | Patokan | Tanpa parameter | - |
| Ridge | Model final | `alpha` = 0,1; 1; 10; 100; 1000 | `alpha` = 1000 |
| *Random forest* | Pembanding | `min_samples_leaf` = 10; 50; 200 dan `max_features` = 0,33; 0,6 (6 konfigurasi) | `min_samples_leaf` = 200, `max_features` = 0,33 |

Pengaturan tetap pada *random forest* adalah `n_estimators` = 100, `max_depth` = `None`, `max_samples` = 0,5, `bootstrap` = `True`, dan `random_state` = 42.

Metrik utama adalah RMSE (*root mean square error*), yaitu akar dari rata-rata kuadrat selisih antara nilai aktual dan prediksi, dalam µg/m³: RMSE = sqrt(rata-rata((y − ŷ)²)). RMSE dipilih karena menghukum galat besar lebih berat, dan galat besar paling merugikan ketika model memprediksi polusi rendah padahal kondisi sebenarnya tinggi. MAE (*mean absolute error*), yaitu rata-rata selisih mutlak antara nilai aktual dan prediksi, menjadi metrik pendamping. Perbaikan relatif terhadap *naive* dihitung sebagai (RMSE *naive* dikurangi RMSE model) dibagi RMSE *naive*.

Data uji dibuka dengan protokol yang ketat. Konfigurasi dibekukan pada *commit* `f3b811f` sebelum data uji dibuka, lalu evaluasi final dijalankan satu kali pada 29 November 2026. Setiap pembukaan berkas uji dicatat pada `Hasil/Tabel/log_pembukaan_data_uji.csv` beserta *hash* berkas dan konfigurasinya, dan penjaga pada kode mencegah pembukaan ganda yang tidak disengaja. Penjaga itu baru teruji saat data uji dibuka. Terdapat satu pengecualian: pada 30 November 2026 berkas uji dibuka kedua kalinya untuk menghitung kepentingan fitur Ridge tanpa melatih ulang model. Pengecualian itu disetujui penulis dan tercatat pada baris kedua log. Selain itu, statistik ringkas periode uji sempat terlihat pada 7 dan 15 November 2026, tetapi tidak dipakai untuk memilih fitur, model, atau pengaturan.

## 5. Hasil

*[Belum diisi]*

## 6. Pembahasan

*[Belum diisi]*

## 7. Etika dan keterbatasan

*[Belum diisi]*

## 8. Kesimpulan dan saran

*[Belum diisi]*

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
