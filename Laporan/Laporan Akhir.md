# Peramalan PM2.5 Beijing 24 Jam ke Depan

**Laporan Akhir Proyek Individu Pembelajaran Mesin**

**Nama:** Muhammad Alif Qadri | **NIM:** D082261018 | **Program:** Magister Teknik Informatika, Universitas Hasanuddin | **Mata kuliah:** Pembelajaran Mesin

> **Status berkas:** draf bertahap. Bagian 1 (Abstrak), 2 (Pendahuluan), dan 3 (Tinjauan pustaka) sudah ditulis. Bagian 4 sampai 9 baru kerangka judul dan ditandai belum diisi. Bagian 10 (Daftar pustaka) sudah memuat rujukan yang dikutip dan diletakkan paling akhir atas permintaan penulis.

## 1. Abstrak

Peramalan konsentrasi PM2.5 untuk 24 jam ke depan berguna bagi pembatasan paparan polusi udara. Evaluasinya menghadapi tiga tantangan, yaitu nilai hilang pada sensor, validasi berurutan waktu, dan pergeseran distribusi antarstasiun. Penelitian ini mengkaji peramalan tersebut sebagai tugas regresi deret waktu pada *dataset* Beijing Multi-Site Air Quality (UCI), yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017). Nilai hilang pada fitur diisi median di dalam *pipeline* pada setiap *fold*, model dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, dan pelatihan memakai 9 stasiun. Pengujian dilakukan pada 20% periode terakhir dari seluruh 12 stasiun, termasuk 3 stasiun yang tidak dipakai dalam pelatihan. Pada validasi, RMSE Ridge adalah 72,83 ± 19,38 µg/m³ dan *naive forecast* 86,82 ± 24,70. Pada data uji, RMSE Ridge 72,27 dan *naive* 88,16, dengan Ridge lebih rendah di semua 12 stasiun. *Random forest* mencapai 71,72, selisih kecil yang jauh di bawah simpangan baku antar-*fold*. Enam skenario perbaikan model tidak menurunkan galat secara bermakna, sehingga galat diduga bersumber dari keterbatasan informasi pada fitur, meskipun dugaan ini belum terbukti. Galat terbesar muncul pada musim dingin (RMSE 106,2 lawan 39,0 pada musim panas). Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji.

## 2. Pendahuluan

Partikel halus PM2.5 adalah partikulat di udara dengan diameter aerodinamis 2,5 mikrometer (µm) atau kurang, yang berasal dari sumber alami seperti kebakaran dan badai debu maupun dari pembakaran bahan bakar dan proses industri [1]. Partikel ini dapat masuk ke saluran pernapasan dan, melalui aliran darah, mencapai sistem organ lain, sehingga pajanannya dikaitkan dengan penyakit pernapasan dan kardiovaskular, dengan anak-anak serta lansia sebagai kelompok yang lebih rentan [1], [2]. Karena itu, prediksi konsentrasi PM2.5 yang akurat dipandang penting untuk melindungi kesehatan masyarakat [3]. Peramalan 24 jam ke depan memberi waktu bagi warga untuk mengatur aktivitas di luar ruangan serta bagi otoritas kesehatan lingkungan untuk menyiapkan imbauan. Penelitian terbaru pada data stasiun pemantau Beijing memakai model berbasis *transformer*, misalnya untuk memperkirakan PM2.5 per jam dari data 24 jam sebelumnya pada 12 stasiun [4]. Penelitian ini memakai *dataset* Beijing Multi-Site Air Quality dari UCI, yang berisi data per jam dari 12 stasiun (Maret 2013 sampai Februari 2017) dan telah dipakai untuk peramalan 24 langkah waktu ke depan dengan model berbasis *transformer* [5]. Namun, tinjauan atas 118 makalah menyebut belum adanya standar evaluasi yang seragam [3], padahal evaluasi yang keliru dapat membuat metode yang tidak kompetitif tampak kompetitif [6]. Kesenjangan itu tampak pada tiga tantangan data. Pertama, nilai hilang pada sensor membuat PM2.5 kosong pada 2,16% jam pengamatan di 9 stasiun pelatihan, dengan rentang kosong terpanjang 343 jam. Dampak pilihan imputasi terhadap prediksi kualitas udara telah dikaji [7], tetapi imputasi yang memakai nilai sesudah rentang kosong itu akan membocorkan informasi masa depan. Kedua, urutan waktu menuntut pembagian yang menjaga kronologi, karena pada evaluasi deret waktu kebocoran data dapat terjadi lewat pembagian maupun praproses [6]. Kebocoran data juga merupakan kegagalan yang meluas pada penelitian berbasis *machine learning* dan menghasilkan skor yang terlalu optimistis [8]. Ketiga, pergeseran distribusi antarstasiun menuntut pengujian pada stasiun yang tidak dipakai untuk melatih model.

Penelitian ini bertujuan meramalkan PM2.5 pada 24 jam ke depan dengan regresi deret waktu. Pertanyaan yang dijawab mencakup seberapa besar Ridge dan *random forest* dapat menurunkan RMSE dibandingkan *naive forecast* dalam evaluasi yang bebas kebocoran, apakah kinerjanya menurun pada stasiun yang tidak dipakai untuk pelatihan, dan di mana galat menumpuk beserta penyebabnya yang paling mungkin. Model dilatih pada 9 dari 12 stasiun dengan 80% periode awal, dipilih dengan `TimeSeriesSplit` lima *fold* berjeda 24 jam, lalu diuji satu kali pada 20% periode terakhir dari seluruh 12 stasiun, termasuk Dingling, Wanliu, dan Shunyi yang tidak dipakai dalam pelatihan. Penelitian ini tidak mengusulkan model baru dan tidak mengklaim skor terbaik, sehingga kontribusinya terletak pada tiga hal, yaitu desain evaluasi bebas kebocoran, pelaporan hasil secara terbuka beserta keterbatasannya, dan analisis kesalahan serta aspek etika. Ridge mencapai RMSE 72,27 pada data uji, 18,0% lebih baik daripada *naive* (88,16) dan lebih baik di semua 12 stasiun. Enam skenario perbaikan model tidak menurunkan galat secara bermakna, dan galat menumpuk pada musim dingin serta puncak polusi. Temuan ini terbatas pada satu periode uji sekitar 9,5 bulan dan tiga stasiun uji. Data uji dipakai satu kali untuk evaluasi akhir, dan satu penggunaan tambahan terbatas pada analisis kepentingan fitur sebagai pengecualian yang dicatat.

## 3. Tinjauan pustaka

Lima penelitian terdekat ditinjau pada Tabel 1, yang semuanya meramalkan PM2.5 dengan data stasiun pemantau Beijing. Empat di antaranya memakai *dataset* Beijing Multi-Site Air Quality dari UCI, dan empat berupa artikel jurnal sedangkan satu berupa *preprint*.

**Tabel 1.** Perbandingan lima penelitian terkait. RMSE antarpenelitian tidak sebanding secara langsung karena horizon, periode uji, stasiun, dan metrik berbeda.

| Rujukan | Data | Horizon | Metode | Metrik dan hasil | Jenis sumber |
|---|---|---|---|---|---|
| Cui dkk., 2023 [4] | 12 stasiun Beijing dari China Meteorological Data Network, 2013 sampai 2017 | PM2.5 per jam diperkirakan dari 24 jam sebelumnya | *Transformer* dan CNN-LSTM-*attention* | MAPE dan MSE. *Transformer* menghasilkan galat lebih rendah | Artikel jurnal |
| Zhang dan Awang, 2025 [5] | UCI Beijing Multi-Site, 12 stasiun. Nilai hilang diisi rata-rata hari sebelum dan sesudahnya. Pembagian 7:1:2, urutan kronologis tidak dinyatakan | 24 langkah waktu dari jendela 96 langkah | ST-*iTransformer* dibandingkan dengan LSTM, CNN-LSTM, GNN-LSTM, DLinear, *Informer*, dan *iTransformer* | RMSE, MAE, MAPE, dan SMAPE. RMSE 2,57% dan MAE 2,70% lebih rendah daripada *iTransformer*. Pembandingnya tidak memuat *naive forecast*. Jumlah stasiun pelatihan divariasikan (3, 6, 9, 12) dan RMSE hanya berbeda 2,8% antara 3 dan 12 stasiun | Artikel jurnal |
| Chauhan dkk., 2026 [9] | UCI Beijing Multi-Site, 12 stasiun. Interpolasi linear dua arah sebelum pembentukan sekuens. Pembagian 80/20 | 1 langkah waktu dari jendela 12 langkah | Jaringan saraf graf dengan atensi fitur dan GRU | R² 93,23%, RMSE 21,66, MAE 12,08. Tanpa uji signifikansi | Artikel jurnal |
| Li dkk., 2022 [10] | UCI Beijing Multi-Site, 12 stasiun. Nilai hilang diisi rata-rata nilai sebelum dan sesudahnya. Pembagian 80/20 tanpa set validasi, urutan acak atau kronologis tidak dinyatakan | 1 sampai 12 jam dan 13 sampai 48 jam | CNN-BiLSTM dengan CBAM, dibandingkan dengan CNN, LSTM, Bi-LSTM, dan CNN-LSTM | RMSE 18,90 pada satu langkah dan 37,33 pada jam ke-13 sampai ke-18 (R² 0,9397 dan 0,6981) | Artikel jurnal |
| Wang dan Du, 2026 [11] | UCI Beijing Multi-Site, 12 stasiun. Pembagian kronologis 70/15/15 pada stempel waktu unik, imputer median di dalam *fold* | 1, 6, dan 24 jam | Ridge, *Elastic Net*, dan XGBoost, dibandingkan dengan *persistence* | RMSE 24 jam: *persistence* 98,151, Ridge 81,872, *Elastic Net* 80,829, XGBoost 82,660. Uji *leave-one-station-out* dengan Ridge: 82,076 | *Preprint* (arXiv) |

Penelitian pada data Beijing didominasi model *deep learning*, yaitu *transformer*, jaringan saraf graf, dan CNN-BiLSTM [4], [5], [9], [10]. Kinerja yang dilaporkan sangat bergantung pada horizon. RMSE sekitar 19 sampai 22 pada satu langkah [9], [10] naik menjadi 37,33 pada jam ke-13 sampai ke-18 [10], sehingga angka pada horizon pendek tidak dapat dijadikan acuan untuk horizon 24 jam. Hanya [5] dan [11] yang meramalkan sekitar 24 langkah ke depan. Pada [11], model linear (Ridge dan *Elastic Net*) setara atau sedikit lebih baik daripada XGBoost, dan perbaikan atas *persistence* berkisar 15,78% sampai 17,65%. Temuan itu menunjukkan bahwa model sederhana dengan acuan *naive* layak untuk dipakai sebagai pembanding, dan pola serupa itulah yang mendasari pemilihan Ridge pada penelitian ini.

Praktik evaluasi pada penelitian-penelitian tersebut beragam. Urutan pembagian data tidak dinyatakan pada [5] dan [10], dan [10] tidak memakai set validasi. Imputasi yang memakai nilai sesudah celah dipakai pada [5], [9], dan [10], padahal urutannya terhadap pembagian data tidak dinyatakan secara jelas, sehingga risiko kebocoran informasi masa depan belum dapat dikesampingkan. Hanya [11] yang menerapkan pembagian kronologis, imputasi di dalam *fold*, dan pengujian pada stasiun yang dikeluarkan dari pelatihan, tetapi [11] tidak melaporkan jeda antara data latih dan uji serta berstatus *preprint*. Dari rujukan yang dibaca, belum ada penelitian yang pada horizon 24 jam sekaligus memakai jeda validasi sebesar horizon, imputasi kausal di dalam *pipeline*, pembanding *naive*, pengujian pada stasiun yang tidak dipakai untuk pelatihan, dan pelaporan hasil negatif. Penelitian ini mengisi celah tersebut. Tinjauan ini berasal dari sampel pencarian dan tidak mencakup seluruh literatur.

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

[11] Y. Wang and R. Du, "Same-hour estimation and multi-horizon forecasting of PM2.5 in Beijing: Model comparison and feature-group contributions," arXiv:2607.07279, 2026. [Online]. Available: https://arxiv.org/abs/2607.07279
