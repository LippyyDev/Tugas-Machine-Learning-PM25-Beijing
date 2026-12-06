# Peramalan PM2.5 Beijing 24 Jam ke Depan

**Laporan Akhir Proyek Individu Pembelajaran Mesin**

**Nama:** Muhammad Alif Qadri | **NIM:** D082261018 | **Program:** Magister Teknik Informatika, Universitas Hasanuddin | **Mata kuliah:** Pembelajaran Mesin

> **Status berkas:** draf bertahap. Bagian 1 (Abstrak), 2 (Pendahuluan), dan 3 (Tinjauan pustaka) sudah ditulis. Bagian 4 sampai 9 baru kerangka judul dan ditandai belum diisi. Bagian 10 (Daftar pustaka) sudah memuat rujukan yang dikutip dan diletakkan paling akhir atas permintaan penulis.

## 1. Abstrak

Peramalan konsentrasi PM2.5 untuk 24 jam ke depan berguna bagi pembatasan paparan polusi udara. Evaluasinya menghadapi tiga tantangan, yaitu nilai hilang pada sensor, validasi berurutan waktu, dan pergeseran distribusi antarstasiun. Penelitian ini mengkaji peramalan tersebut sebagai tugas regresi deret waktu pada *dataset* Beijing Multi-Site Air Quality (UCI), yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017). Nilai hilang pada fitur diisi median di dalam *pipeline* pada setiap *fold*, model dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, dan pelatihan memakai 9 stasiun. Pengujian dilakukan pada 20% periode terakhir dari seluruh 12 stasiun, termasuk 3 stasiun yang tidak dipakai dalam pelatihan. Pada validasi, RMSE Ridge adalah 72,83 ± 19,38 µg/m³ dan *naive forecast* 86,82 ± 24,70. Pada data uji, RMSE Ridge 72,27 dan *naive* 88,16, dengan Ridge lebih rendah di semua 12 stasiun. *Random forest* mencapai 71,72, selisih kecil yang jauh di bawah simpangan baku antar-*fold*. Enam skenario perbaikan model tidak menurunkan galat secara bermakna, sehingga galat diduga bersumber dari keterbatasan informasi pada fitur, meskipun dugaan ini belum terbukti. Galat terbesar muncul pada musim dingin (RMSE 106,2 lawan 39,0 pada musim panas). Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji.

## 2. Pendahuluan

Partikel halus PM2.5 adalah partikulat di udara dengan diameter aerodinamis 2,5 mikrometer (µm) atau kurang, yang berasal dari sumber alami seperti kebakaran dan badai debu maupun dari pembakaran bahan bakar dan proses industri [1]. Partikel ini dapat masuk ke saluran pernapasan dan, melalui aliran darah, mencapai sistem organ lain, sehingga pajanannya dikaitkan dengan penyakit pernapasan dan kardiovaskular, dengan anak-anak serta lansia sebagai kelompok yang lebih rentan [1], [2]. Karena itu, prediksi konsentrasi PM2.5 yang akurat dipandang penting untuk melindungi kesehatan masyarakat [3]. Peramalan 24 jam ke depan memberi waktu bagi warga untuk mengatur aktivitas di luar ruangan serta bagi otoritas kesehatan lingkungan untuk menyiapkan imbauan. Penelitian terbaru pada data stasiun pemantau Beijing memakai model berbasis *transformer*, misalnya untuk memperkirakan PM2.5 per jam dari data 24 jam sebelumnya pada 12 stasiun [4]. Penelitian ini memakai *dataset* Beijing Multi-Site Air Quality dari UCI, yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017) dan telah dipakai untuk peramalan 24 langkah waktu ke depan dengan model berbasis *transformer* [5]. Namun, tinjauan atas 118 makalah menyebut belum adanya standar evaluasi yang seragam [3], padahal evaluasi yang keliru dapat membuat metode yang kurang baik tampak kompetitif [6]. Kesenjangan itu tampak pada tiga tantangan data. Pertama, sensor tidak selalu merekam data, sehingga PM2.5 kosong pada 2,16% jam pengamatan di 9 stasiun pelatihan, dengan rentang kosong terpanjang 343 jam. Pengaruh pilihan imputasi (pengisian nilai kosong) terhadap prediksi kualitas udara telah dikaji [7], tetapi imputasi yang memakai nilai sesudah rentang kosong akan membocorkan informasi masa depan. Kedua, data berurutan waktu harus dibagi dengan menjaga kronologi, karena kebocoran data (informasi dari masa depan ikut terpakai saat melatih model) dapat terjadi lewat pembagian maupun praproses [6]. Kebocoran data juga meluas pada penelitian berbasis *machine learning* dan menghasilkan skor yang terlalu optimistis [8]. Ketiga, karakteristik data berbeda antarstasiun (pergeseran distribusi), sehingga model perlu diuji pada stasiun yang tidak dipakai untuk melatihnya.

Penelitian ini bertujuan meramalkan PM2.5 pada 24 jam ke depan dengan regresi deret waktu. Pertanyaan yang dijawab mencakup seberapa besar regresi Ridge dan *random forest* dapat menurunkan RMSE (akar rerata kuadrat galat, dalam µg/m³) dibandingkan *naive forecast* (tebakan bahwa PM2.5 24 jam lagi sama dengan PM2.5 saat ini) dalam evaluasi yang bebas kebocoran, apakah kinerjanya menurun pada stasiun yang tidak dipakai untuk pelatihan, dan di mana galat menumpuk beserta penyebabnya yang paling mungkin. Model dilatih pada 9 dari 12 stasiun dengan 80% periode awal, dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, lalu diuji satu kali pada 20% periode terakhir dari seluruh 12 stasiun, termasuk Dingling, Wanliu, dan Shunyi yang tidak dipakai dalam pelatihan. Penelitian ini tidak mengusulkan model baru dan tidak mengklaim skor terbaik, sehingga kontribusinya terletak pada tiga hal: desain evaluasi bebas kebocoran, pelaporan hasil secara terbuka beserta keterbatasannya, serta analisis kesalahan dan aspek etika. Ridge mencapai RMSE 72,27 pada data uji, 18,0% lebih baik daripada *naive* (88,16) dan lebih baik di semua 12 stasiun. Enam skenario perbaikan model tidak menurunkan galat secara bermakna, dan galat menumpuk pada musim dingin serta puncak polusi. Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji. Data uji dipakai satu kali untuk evaluasi akhir, dan satu penggunaan tambahan terbatas pada analisis kepentingan fitur sebagai pengecualian yang dicatat.

## 3. Tinjauan pustaka

Tinjauan ini membahas lima penelitian yang meramalkan atau memperkirakan PM2.5 dengan data stasiun pemantau Beijing. Empat di antaranya memakai *dataset* Beijing Multi-Site Air Quality [5], [9], [10], [11]. Satu penelitian lainnya [4] memakai data 12 stasiun Beijing dari China Meteorological Data Network. Uraiannya mengikuti empat hal, yaitu model yang dipakai, hasil pada tiap horizon, penanganan nilai hilang dan data antarstasiun, serta rancangan validasi.

Dua penelitian pertama memakai model berbasis *transformer*. Cui dkk. [4] memperkirakan PM2.5 per jam dari data 24 jam sebelumnya dan membandingkan *transformer* dengan CNN-LSTM-*attention*. Galat diukur dengan MAPE (persentase galat rata-rata) dan MSE (rerata kuadrat galat), dan hasilnya menunjukkan bahwa *transformer* menghasilkan galat yang lebih rendah. Zhang dan Awang [5] meramalkan 24 langkah waktu dari 96 langkah sebelumnya pada 12 stasiun UCI memakai ST-*iTransformer*. RMSE model ini 2,57% dan MAE (rerata galat absolut)-nya 2,70% lebih rendah daripada *iTransformer*.

Dua penelitian berikutnya memakai model *deep learning* untuk horizon pendek. Chauhan dkk. [9] menggabungkan jaringan saraf graf, yaitu model yang menghubungkan stasiun berdasarkan jarak Haversine 30 km, dengan GRU dan atensi fitur. Model itu meramalkan satu langkah waktu dari 12 langkah sebelumnya. Pada data uji, penelitian tersebut melaporkan R² 93,23%, RMSE 21,66, dan MAE 12,08. Li dkk. [10] memakai CNN-BiLSTM dengan CBAM untuk horizon 1 sampai 12 jam dan 13 sampai 48 jam. RMSE-nya 18,90 pada satu langkah (R² 0,9397) dan 37,33 pada jam ke-13 sampai ke-18 (R² 0,6981). R² adalah koefisien determinasi, yang bernilai 1 jika prediksi sempurna dan 0 jika tidak lebih baik daripada menebak nilai rerata.

Xie dan Tummala [11] membandingkan enam algoritma pada peramalan 24 jam ke depan, yaitu CatBoost, AdaBoost, XGBoost, LightGBM, GBM, dan *random forest*. RMSE terbaiknya 97,02 ± 12,15 pada CatBoost dengan R² 0,078 ± 0,061, sedangkan algoritma lain berada pada 97,24 sampai 99,78. Selisih antaralgoritma hanya sekitar 2 sampai 3%, dan nilai R² yang kecil berarti model terbaik pun hanya sedikit lebih baik daripada menebak rerata.

Angka dari kelima penelitian itu berasal dari horizon, periode uji, stasiun, dan metrik yang berbeda, sehingga tidak dapat dibandingkan langsung. Arahnya tetap dapat dibaca: galat naik tajam ketika horizon bertambah, sehingga hasil pada satu langkah waktu tidak dapat dijadikan acuan untuk horizon 24 jam. Hanya [5] dan [11] yang berada pada horizon 24 langkah, dan hanya [11] yang melaporkan R² pada horizon itu. Pola ini sejalan dengan pilihan penelitian ini untuk memakai model linear yang sederhana, yaitu Ridge, dengan *naive forecast* sebagai pembanding.

Penanganan nilai hilang berbeda pada tiap penelitian, mulai dari [5] yang mengisi nilai hilang (kurang dari 0,5% data) dengan rerata hari sebelum dan sesudahnya. Pada [9] dipakai interpolasi linear dua arah sebelum data disusun menjadi sekuens, dan Li dkk. [10] mengisinya dengan rerata nilai sebelum dan sesudahnya. Ketiga cara itu memakai nilai yang muncul sesudah celah, padahal urutan pengisian terhadap pembagian data tidak dijelaskan dengan tegas. Karena itu, kemungkinan kebocoran informasi masa depan belum dapat disingkirkan. Xie dan Tummala [11] melakukan imputasi dan penskalaan di dalam setiap *fold*, dan pada tahap kendali mutu mereka menyisihkan celah lebih dari 3 jam serta nilai di atas 500.

Perbedaan antarstasiun hanya disinggung secara tidak langsung. Pada [5], model dilatih dengan 3, 6, 9, dan 12 stasiun, dan RMSE-nya hanya berbeda 2,8% antara 3 dan 12 stasiun. Hasil itu dapat dibaca sebagai petunjuk bahwa tambahan stasiun hanya memberi sedikit informasi baru, tetapi belum menjadi pengujian pada stasiun yang dikeluarkan dari pelatihan.

Rancangan validasi juga beragam: urutan pembagian data tidak dinyatakan pada [5] dan [10], dan [10] tidak memakai set validasi. Penelitian [9] memakai pembagian 80/20 dengan set validasi, tetapi tidak melaporkan uji signifikansi. Xie dan Tummala [11] memakai pembagian kronologis 70/30 dan validasi silang deret waktu lima *fold* untuk penyetelan, dan temuan mereka bahwa validasi silang acak menaikkan skor secara berlebihan sejalan dengan peringatan kebocoran data pada [6] dan [8]. Pada bagian yang dibaca penulis, [11] tidak menyebut jeda antara data latih dan validasi. Baik [5] maupun [11] juga tidak memakai *naive forecast* sebagai pembanding, padahal keduanya meramalkan 24 langkah.

Dari rujukan yang dibaca, belum ada penelitian yang pada horizon 24 jam sekaligus memakai jeda validasi sebesar horizon, imputasi kausal (hanya memakai nilai sebelum waktu prediksi) di dalam *pipeline*, pembanding *naive*, pengujian pada stasiun yang tidak dipakai untuk pelatihan, dan pelaporan hasil negatif. Penelitian ini mengisi celah tersebut. Tinjauan ini berasal dari sampel pencarian dan tidak mencakup seluruh literatur.

## 4. Data dan metodologi

*[Belum diisi]*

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
