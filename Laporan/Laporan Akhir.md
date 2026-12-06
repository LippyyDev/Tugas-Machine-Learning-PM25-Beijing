# Peramalan PM2.5 Beijing 24 Jam ke Depan

**Laporan Akhir Proyek Individu Pembelajaran Mesin**

**Nama:** Muhammad Alif Qadri | **NIM:** D082261018 | **Program:** Magister Teknik Informatika, Universitas Hasanuddin | **Mata kuliah:** Pembelajaran Mesin

> **Status berkas:** draf bertahap. Bagian 1 (Abstrak) dan 2 (Pendahuluan) sudah ditulis. Bagian 3 sampai 9 baru kerangka judul dan ditandai belum diisi. Bagian 10 (Daftar pustaka) sudah memuat rujukan yang dikutip dan diletakkan paling akhir atas permintaan penulis.

## 1. Abstrak

Peramalan konsentrasi PM2.5 untuk 24 jam ke depan berguna bagi pembatasan paparan polusi udara. Evaluasinya menghadapi tiga tantangan, yaitu nilai hilang pada sensor, validasi berurutan waktu, dan pergeseran distribusi antarstasiun. Penelitian ini mengkaji peramalan tersebut sebagai tugas regresi deret waktu pada *dataset* Beijing Multi-Site Air Quality (UCI), yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017). Nilai hilang pada fitur diisi median di dalam *pipeline* pada setiap *fold*, model dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, dan pelatihan memakai 9 stasiun. Pengujian dilakukan pada 20% periode terakhir dari seluruh 12 stasiun, termasuk 3 stasiun yang tidak dipakai dalam pelatihan. Pada validasi, RMSE Ridge adalah 72,83 ± 19,38 µg/m³ dan *naive forecast* 86,82 ± 24,70. Pada data uji, RMSE Ridge 72,27 dan *naive* 88,16, dengan Ridge lebih rendah di semua 12 stasiun. *Random forest* mencapai 71,72, selisih kecil yang jauh di bawah simpangan baku antar-*fold*. Enam skenario perbaikan model tidak menurunkan galat secara bermakna, sehingga galat diduga bersumber dari keterbatasan informasi pada fitur, meskipun dugaan ini belum terbukti. Galat terbesar muncul pada musim dingin (RMSE 106,2 lawan 39,0 pada musim panas). Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji.

## 2. Pendahuluan

Partikel halus PM2.5 adalah partikulat di udara dengan diameter aerodinamis 2,5 mikrometer (µm) atau kurang, yang berasal dari sumber alami seperti kebakaran dan badai debu maupun dari pembakaran bahan bakar dan proses industri [1]. Partikel ini dapat masuk ke saluran pernapasan dan, melalui aliran darah, mencapai sistem organ lain, sehingga pajanannya dikaitkan dengan penyakit pernapasan dan kardiovaskular, dengan anak-anak serta lansia sebagai kelompok yang lebih rentan [1], [2]. Karena itu, prediksi konsentrasi PM2.5 yang akurat dipandang penting untuk melindungi kesehatan masyarakat [3]. Peramalan 24 jam ke depan memberi waktu bagi warga untuk mengatur aktivitas di luar ruangan serta bagi otoritas kesehatan lingkungan untuk menyiapkan imbauan. Penelitian terbaru pada data stasiun pemantau Beijing memakai model berbasis *transformer*, misalnya untuk memperkirakan PM2.5 per jam dari data 24 jam sebelumnya pada 12 stasiun [4]. Penelitian ini memakai *dataset* Beijing Multi-Site Air Quality dari UCI, yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017) dan telah dipakai untuk peramalan 24 langkah waktu ke depan dengan model berbasis *transformer* [5]. Namun, tinjauan atas 118 makalah menyebut belum adanya standar evaluasi yang seragam [3], padahal evaluasi yang keliru dapat membuat metode yang tidak kompetitif tampak kompetitif [6]. Kesenjangan itu tampak pada tiga tantangan data. Pertama, nilai hilang pada sensor membuat PM2.5 kosong pada 2,16% jam pengamatan di 9 stasiun pelatihan, dengan rentang kosong terpanjang 343 jam. Dampak pilihan imputasi terhadap prediksi kualitas udara telah dikaji [7], tetapi imputasi yang memakai nilai sesudah rentang kosong itu akan membocorkan informasi masa depan. Kedua, urutan waktu menuntut pembagian yang menjaga kronologi, karena pada evaluasi deret waktu kebocoran data dapat terjadi lewat pembagian maupun praproses [6]. Kebocoran data juga merupakan kegagalan yang meluas pada penelitian berbasis *machine learning* dan menghasilkan skor yang terlalu optimistis [8]. Ketiga, pergeseran distribusi antarstasiun menuntut pengujian pada stasiun yang tidak dipakai untuk melatih model.

Penelitian ini bertujuan meramalkan PM2.5 pada 24 jam ke depan dengan regresi deret waktu. Pertanyaan yang dijawab mencakup seberapa besar Ridge dan *random forest* dapat menurunkan RMSE dibandingkan *naive forecast* dalam evaluasi yang bebas kebocoran, apakah kinerjanya menurun pada stasiun yang tidak dipakai untuk pelatihan, dan di mana galat menumpuk beserta penyebabnya yang paling mungkin. Model dilatih pada 9 dari 12 stasiun dengan 80% periode awal, dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, lalu diuji satu kali pada 20% periode terakhir dari seluruh 12 stasiun, termasuk Dingling, Wanliu, dan Shunyi yang tidak dipakai dalam pelatihan. Penelitian ini tidak mengusulkan model baru dan tidak mengklaim skor terbaik, sehingga kontribusinya terletak pada tiga hal, yaitu desain evaluasi bebas kebocoran, pelaporan hasil secara terbuka beserta keterbatasannya, dan analisis kesalahan serta aspek etika. Ridge mencapai RMSE 72,27 pada data uji, 18,0% lebih baik daripada *naive* (88,16) dan lebih baik di semua 12 stasiun. Enam skenario perbaikan model tidak menurunkan galat secara bermakna, dan galat menumpuk pada musim dingin serta puncak polusi. Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji. Data uji dipakai satu kali untuk evaluasi akhir, dan satu penggunaan tambahan terbatas pada analisis kepentingan fitur sebagai pengecualian yang dicatat.

## 3. Tinjauan pustaka

*[Belum diisi]*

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
