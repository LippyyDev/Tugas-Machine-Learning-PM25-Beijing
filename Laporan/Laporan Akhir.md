# Peramalan PM2.5 Beijing 24 Jam ke Depan

**Laporan Akhir Proyek Individu Pembelajaran Mesin**

**Nama:** Muhammad Alif Qadri | **NIM:** D082261018 | **Program:** Magister Teknik Informatika, Universitas Hasanuddin | **Mata kuliah:** Pembelajaran Mesin

> **Status berkas:** draf bertahap. Bagian 1 (Abstrak) dan 2 (Pendahuluan) sudah ditulis. Bagian 3 sampai 9 baru kerangka judul dan ditandai belum diisi. Bagian 10 (Daftar pustaka) sudah memuat rujukan yang dikutip dan diletakkan paling akhir atas permintaan penulis.

## 1. Abstrak

Penelitian ini meramalkan konsentrasi PM2.5 untuk 24 jam ke depan sebagai tugas regresi deret waktu pada *dataset* Beijing Multi-Site Air Quality (UCI), yang memuat data per jam dari 12 stasiun pada Maret 2013 sampai Februari 2017. Tiga tantangan menjadi perhatian utama, yaitu nilai hilang pada sensor, validasi berurutan waktu, dan pergeseran distribusi antarstasiun. Nilai hilang pada fitur diisi median di dalam *pipeline* pada setiap *fold*, validasi memakai `TimeSeriesSplit` lima *fold* dengan jeda 24 jam, dan model dilatih pada 9 stasiun lalu diuji pada 20% periode terakhir dari 12 stasiun, termasuk 3 stasiun yang tidak pernah dilihat saat pelatihan. Pada validasi, RMSE Ridge 72,83 ± 19,38 µg/m³ dan *naive forecast* 86,82 ± 24,70. Pada data uji yang dibuka satu kali, RMSE Ridge 72,27 dan *naive* 88,16, dengan Ridge lebih rendah di semua 12 stasiun. *Random forest* mencapai 71,72, selisih kecil yang tidak mengubah pilihan model. Enam percobaan tambahan tidak menurunkan galat secara bermakna, sehingga galat diduga berasal dari keterbatasan informasi pada fitur, dugaan yang belum terbukti. Galat menumpuk pada musim dingin (RMSE 106,2 lawan 39,0 pada musim panas). Hasil ini berlaku untuk satu periode uji sekitar 9,5 bulan dan tiga stasiun uji.

## 2. Pendahuluan

### 2.1 Konteks

Partikel halus PM2.5 adalah partikulat di udara dengan diameter aerodinamis 2,5 mikrometer (µm) atau kurang [1]. Partikel ini berasal dari sumber alami seperti gunung api, kebakaran, dan badai debu, maupun dari kegiatan manusia, terutama pembakaran biomassa dan bahan bakar serta proses industri [1]. Ukurannya yang halus membuat partikel dapat masuk ke saluran pernapasan dan, melalui aliran darah, mencapai sistem organ lain [1]. Pajanannya dikaitkan dengan penyakit pada sistem pernapasan dan perubahan pada sistem kardiovaskular, misalnya aritmia dan kenaikan tekanan darah [1]. Dampak kesehatan itu berbeda antarkelompok umur, dan anak-anak serta lansia disebut lebih rentan daripada kelompok lain [2].

Karena dampak tersebut, prediksi konsentrasi PM2.5 yang akurat dipandang penting untuk mengendalikan polusi udara dan melindungi kesehatan masyarakat [3]. Peramalan untuk satu hari ke depan memberi waktu bagi warga untuk mengatur jadwal aktivitas di luar ruangan dan bagi otoritas kesehatan lingkungan untuk menyiapkan imbauan, misalnya pemakaian masker. Penelitian ini memilih horizon 24 jam karena kebutuhan pengguna tersebut, sebab peringatan satu jam sebelumnya terlalu singkat untuk mengubah rencana, dan pilihan itu tidak didasarkan pada kekuatan *baseline*.

*Dataset* yang dipakai adalah Beijing Multi-Site Air Quality dari UCI. Isinya data per jam dari 12 stasiun pemantau, mulai 1 Maret 2013 sampai 28 Februari 2017, yang mencakup PM2.5, polutan lain, dan variabel cuaca. Penelitian terbaru pada data Beijing banyak memakai model *deep learning*, misalnya perbandingan *transformer* dan CNN-LSTM-*attention* pada PM2.5 per jam di 12 stasiun [4]. Tinjauan atas 118 makalah *deep learning* untuk prediksi PM2.5 menyebut belum adanya standar evaluasi yang seragam [3]. Skor suatu model baru dapat dipercaya jika evaluasinya benar, sebab praktik evaluasi yang keliru dapat membuat metode yang sebenarnya tidak kompetitif tampak kompetitif [5]. Karena itu, penelitian ini menempatkan desain evaluasi lebih dahulu daripada kerumitan model, dan memakai model sederhana sebagai pembanding yang jujur.

Tiga tantangan yang diwajibkan pada tugas ini semuanya muncul pada data tersebut. Tantangan pertama adalah nilai hilang pada sensor, yang pada data latih 9 stasiun membuat PM2.5 kosong pada 2,16% jam, tersebar dalam 1.730 rentang berturut-turut dengan rentang terpanjang 343 jam. Pilihan imputasi memengaruhi hasil prediksi kualitas udara, dan dampaknya telah dikaji pada delapan metode imputasi [6], tetapi imputasi yang melihat nilai sesudah rentang kosong akan membocorkan masa depan. Tantangan kedua adalah urutan waktu, sehingga pembagian acak tidak boleh dipakai, apalagi karena kebocoran data merupakan kegagalan yang meluas pada penelitian berbasis *machine learning* dan menghasilkan skor yang terlalu optimistis [7]. Tantangan ketiga adalah pergeseran distribusi antarstasiun, yaitu apakah model tetap dapat bekerja di stasiun yang tidak dipakai untuk melatihnya.

Untuk menghadapi ketiganya, model dilatih pada 9 dari 12 stasiun dengan memakai 80% periode awal. Tiga stasiun lainnya, yaitu Dingling, Wanliu, dan Shunyi, tidak dipakai untuk pelatihan, *tuning*, imputasi, *scaling*, maupun pemilihan fitur. Pengujian dilakukan satu kali pada 20% periode terakhir (mulai 12 Mei 2016 pukul 19.00) dari seluruh 12 stasiun dengan batas waktu yang sama, dan hasilnya dilaporkan terpisah untuk stasiun latih dan stasiun uji. Pemilihan model memakai `TimeSeriesSplit` lima *fold* dengan jeda 24 jam pada data latih itu. Praktik ini sejalan dengan anjuran [8] untuk memperhitungkan ketergantungan temporal, menghitung statistik skala dan imputasi hanya dari data latih, serta memakai data uji satu kali.

Metrik utama adalah RMSE (*Root Mean Square Error*), karena galat besar paling merugikan, terutama saat model memprediksi polusi rendah padahal kondisi sebenarnya tinggi dan warga tidak akan menerima peringatan. MAE (*Mean Absolute Error*) menjadi metrik pendamping. Sebagai acuan, *baseline* yang diwajibkan adalah *naive forecast*, yaitu nilai PM2.5 pada jam t yang dipakai sebagai tebakan untuk jam t+24.

### 2.2 Rumusan masalah

Masalah yang dikaji adalah peramalan konsentrasi PM2.5 pada 24 jam ke depan di Beijing sebagai tugas regresi deret waktu, dengan masukan berupa riwayat PM2.5, polutan lain, dan cuaca yang tersedia sampai jam prediksi. Hasilnya ditujukan bagi warga dan otoritas kesehatan lingkungan sebagai dasar untuk membatasi paparan polusi udara itu. Rumusan ini diturunkan menjadi empat pertanyaan penelitian berikut:

1. Bagaimana penanganan nilai hilang, validasi berurutan waktu, dan pemisahan stasiun dirancang agar evaluasi bebas dari kebocoran data?
2. Seberapa besar Ridge dan *random forest* menurunkan RMSE dibandingkan *naive forecast* pada validasi dan pada data uji, dan apakah selisih antarmodel lebih besar daripada simpangan baku antar-*fold*?
3. Apakah kinerja model menurun pada stasiun yang tidak dipakai untuk pelatihan?
4. Di mana galat model menumpuk, dan apa penyebab yang paling mungkin menurut diagnosis *learning curve* serta enam percobaan tambahan?

### 2.3 Kontribusi

Penelitian ini tidak mengusulkan model baru dan tidak mengklaim skor terbaik pada *dataset* ini. Kontribusinya ada pada empat hal berikut:

1. **Desain evaluasi bebas kebocoran.** Desain 9 stasiun latih dan 3 stasiun uji memakai satu batas waktu untuk semua stasiun, dengan *fold* yang dibuat dari stempel waktu unik dan jeda 24 jam yang dihitung per jam. Penjaga di *notebook* mencatat setiap pembukaan data uji, sedangkan besar kebocoran pada alternatif pembagian murni per stasiun belum diukur.
2. **Hasil yang dilaporkan apa adanya.** Pada data uji, Ridge mencapai RMSE 72,27 dan MAE 50,46, atau 18,0% lebih baik daripada *naive* (88,16), dan lebih baik di semua 12 stasiun. Perbaikan di 3 stasiun uji (18,7%) setara dengan 9 stasiun latih (17,8%), sehingga biaya pergeseran stasiun tidak terlihat pada data ini. *Random forest* sedikit lebih rendah (71,72), tetapi model final tetap Ridge sesuai aturan yang telah ditulis sebelum data uji dibuka.
3. **Hasil negatif yang terdokumentasi.** Enam percobaan tambahan (fitur *lag* dan *rolling*, kalender siklik, selisih `TEMP` dan `DEWP`, interaksi musim, PM2.5 stasiun tetangga, dan *gradient boosting*) tidak menurunkan galat secara bermakna. Perbaikan terbaik hanya 0,35 dari 72,83, jauh di bawah simpangan baku antar-*fold* yang sekitar 19. Diagnosis *learning curve* mengarah pada keterbatasan informasi fitur pada horizon 24 jam, tetapi dugaan ini belum terbukti.
4. **Analisis kesalahan dan etika.** Galat menumpuk pada musim dingin dan puncak polusi. Ridge hanya mendeteksi 1,2% jam dengan PM2.5 di atas 250, sedangkan *naive* mendeteksi 36,3%, sehingga model ini lebih cocok sebagai alat bantu keputusan manusia daripada peringatan otomatis.

Beberapa batas perlu disampaikan sejak awal. Periode uji hanya sekitar 9,5 bulan dan tidak mencakup Maret sampai awal Mei, sehingga hasilnya belum menunjukkan stabilitas lintas musim. Stasiun ujinya hanya tiga. Data uji dibuka satu kali pada evaluasi final, dan satu pembukaan tambahan dilakukan khusus untuk kepentingan fitur sebagai pengecualian protokol yang tercatat di log. Statistik ringkas periode uji juga pernah terlihat sebelum desain dikunci, tetapi tidak dipakai untuk memilih fitur, model, atau pengaturan.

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

[5] H. Hewamalage, K. Ackermann, and C. Bergmeir, "Forecast evaluation for data scientists: Common pitfalls and best practices," *Data Min. Knowl. Discov.*, vol. 37, no. 2, pp. 788–832, 2023, doi: 10.1007/s10618-022-00894-5.

[6] V. Hua, T. Nguyen, M.-S. Dao, H. D. Nguyen, and B. T. Nguyen, "The impact of data imputation on air quality prediction problem," *PLOS ONE*, vol. 19, no. 9, Art. no. e0306303, 2024, doi: 10.1371/journal.pone.0306303.

[7] S. Kapoor and A. Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science," *Patterns*, vol. 4, no. 9, Art. no. 100804, 2023, doi: 10.1016/j.patter.2023.100804.

[8] M. A. Lones, "Avoiding common machine learning pitfalls," *Patterns*, vol. 5, no. 10, Art. no. 101046, 2024, doi: 10.1016/j.patter.2024.101046.
