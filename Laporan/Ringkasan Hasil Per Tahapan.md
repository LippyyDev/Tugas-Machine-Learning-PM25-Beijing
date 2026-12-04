# Ringkasan Hasil Per Tahapan: Peramalan PM2.5 Beijing

Berisi inti hasil tiap tahap, diperbarui setiap satu tahap selesai. Rincian lengkap tahap 1 ada di `Proposal/Proposal Proyek ML PM25 Beijing (Versi Panjang).md`.

| Tahap | Status |
|---|---|
| 1. Proposal dan rumusan masalah | Selesai sebagian (draf selesai, menunggu konfirmasi dosen) |
| 2. EDA dan praproses | Selesai, dijalankan penuh 21 Nov 2026 pada desain 9/3 (lokal dan Colab, angka sama). Angka di bawah memakai data latih 9 stasiun |
| 3. Skema validasi | Desain 9/3 sudah diimplementasikan dan dijalankan 21 Nov 2026 (skema, pengecekan otomatis, dan alasan ada di *notebook* Tahap 3). Penjaga pembukaan data uji ada di bagian 3.3 dan protokol (disetujui penulis 29 Nov 2026) di `Protokol Evaluasi Data Uji.md`. Penjaga hanya mencegah pembukaan ganda yang tidak disengaja, dan baru teruji saat data uji dibuka. Literatur pendukung: lihat `Proposal/Catatan Verifikasi Referensi.md` (aturan `gap` sama dengan horizon belum punya sumber *peer review* yang terbaca) |
| 4. *Baseline* | Selesai, hasil validasi 9 stasiun latih (dijalankan 21 Nov 2026) |
| 5. Model lanjutan dan *tuning* | Selesai: model lanjutan Ridge `alpha=1000` (RMSE 72,83 ± 19,38 lawan *naive* 86,82), fitur F1. Pembanding *random forest* (RMSE 72,91 ± 19,40, tidak terbedakan dari Ridge). Konfigurasi dibekukan di 6.2 (29 Nov 2026) |
| 6. Evaluasi dan diagnosis | Selesai (29 Nov 2026): percobaan memperbaiki *underestimation* (versi *notebook* sebelum 1 Des 2026, tidak ada kandidat yang menggantikan Ridge) dan *learning curve* dengan diagnosis bias dan varians (6.1) selesai. Konfigurasi dibekukan (commit `f3b811f`) dan evaluasi final pada data uji dijalankan satu kali (29 Nov 2026): Ridge RMSE 72,27 dan MAE 50,46 pada data uji |
| 7. Analisis kesalahan dan etika | Selesai (30 Nov 2026): galat per musim, jam, stasiun, dan rentang, kepentingan fitur, empat pertanyaan etis |
| Kesimpulan (Slide 9) | Selesai (1 Des 2026), lima poin teks yang merangkum Tahap 1 sampai 7. Angkanya sama dengan tabel di bawah |

## Revisi desain evaluasi (16 Nov 2026)

![Pembagian data: 9 stasiun latih, 3 stasiun uji, uji 20% periode terakhir](../Hasil/Gambar/t2_02_pembagian_data.png)

Keputusan penulis 16 Nov 2026 menggantikan skema "latih di Tiantan, uji di Dingling" (opsi A) dengan desain berikut. Panduan dosen hanya menetapkan uji = 20% periode terakhir dan tantangan "uji model di stasiun lain".

- **Desain:** 9 stasiun latih dan 3 stasiun uji. Waktu 80% awal untuk latih, 20% akhir untuk uji, dengan satu stempel waktu batas untuk semua stasiun. Uji final dibuka satu kali pada 20% akhir dari 12 stasiun, dilaporkan terpisah untuk 9 stasiun latih dan 3 stasiun uji.
- **Porsi baris:** latih 60%, uji 20%, tidak dipakai 20% (80% awal dari 3 stasiun uji, sengaja tidak dipakai agar model belum pernah melihat stasiun itu sebelum diuji).
- **Tiga stasiun uji: Dingling, Wanliu, Shunyi [Keputusan penulis, 16 Nov 2026, ditetapkan sebelum data uji dibuka].** Dasarnya aturan: urutan ke-1, ke-6, dan ke-12 menurut jarak Wasserstein PM2.5 terhadap gabungan 11 stasiun lain, hanya dari data sebelum batas waktu (Dingling paling berbeda, Wanliu sedang, Shunyi paling mirip). *Notebook* 2.2 memeriksa bahwa aturan itu masih menghasilkan daftar yang sama. Mengubahnya berarti mengubah keputusan dan menjalankan ulang semua hasil.
- **Pembagian murni per stasiun pada seluruh periode ditolak:** jam yang sama muncul di data latih dan uji, dan korelasi PM2.5 antar stasiun pada jam yang sama median 0,88, sehingga bocor lewat waktu. Besar kebocoran belum diukur.
- **Syarat teknis:** *fold* dibuat dari stempel waktu unik, `gap` 24 jam dihitung per jam, dan data tidak dipotong menurut urutan stasiun.
- **Pemeriksaan data mentah (16 Nov 2026, dari 12 CSV di repo):** setiap stasiun 35.064 baris, rentang waktu identik, tanpa duplikat waktu. Jumlah PM2.5 kosong berbeda antar stasiun (382 di Wanliu sampai 953 di Huairou, seluruh periode).
- **Dampak:** *notebook* menerapkan desain ini dan dijalankan penuh 21 Nov 2026. Hasil Tahap 2 sampai 4 di bawah dan berkas di `Hasil/Tabel/` (kecuali `t2_tabel_transfer.csv`, sisa pilot) berasal dari jalan itu. Dasar pemilihan Dingling di versi pilot tetap berguna sebagai bahan memilih stasiun uji.
- **Identitas stasiun tidak dipakai sebagai fitur** (ditetapkan 16 Nov 2026, dikukuhkan 21 Nov 2026). Alasannya: tiga stasiun uji tidak pernah muncul di data latih, dan validasi 5 *fold* hanya memakai 9 stasiun latih sehingga tidak bisa menilai manfaat fitur ini untuk stasiun baru. Dampaknya pada akurasi di stasiun latih belum diuji.

## Tahap 1. Proposal

- **Topik dan *dataset*:** peramalan PM2.5 per jam, regresi deret waktu, Beijing Multi-Site Air Quality (UCI, 12 stasiun, 1 Maret 2013 sampai 28 Februari 2017).
- **Rumusan masalah:** memprediksi kadar PM2.5 untuk 24 jam ke depan di Beijing dari riwayat PM2.5, polutan lain, dan cuaca sampai jam prediksi, sebagai dasar bagi warga dan otoritas kesehatan lingkungan untuk membatasi paparan polusi udara.
- **Metrik utama:** RMSE (*Root Mean Square Error*), karena galat besar dihukum lebih berat dan paling merugikan, terutama saat model memprediksi polusi rendah padahal kondisi sebenarnya sedang tinggi. Pendamping: MAE.
- **Validasi:** data diurutkan menurut waktu, 20% terakhir sebagai data uji (dibuka satu kali), `TimeSeriesSplit` pada 80% awal.
- ***Baseline*:** *naive forecast*. Model lanjutan: Ridge. Pembanding: *random forest* (23 Nov 2026).
- **Tiga tantangan:** nilai hilang (imputasi kausal di dalam *pipeline*), validasi berurutan waktu (tanpa kebocoran), pergeseran distribusi (rencana awal: latih dan validasi di satu stasiun utama, uji di stasiun lain. Diganti 16 Nov 2026 menjadi 9 stasiun latih dan 3 stasiun uji, lihat bagian Revisi desain evaluasi).
- **Keputusan yang sudah ditetapkan:** horizon 24 jam (alasan: waktu bagi warga untuk membatasi paparan), skema uji stasiun lain berupa latih di satu stasiun lalu uji di stasiun lain, nilai ekstrem 999 dipertahankan, stasiun utama Tiantan. Ditambah 15 Nov 2026: stasiun uji Dingling dan tanpa *forward fill* (dasar di tahap 2). Skema uji stasiun lain dan stasiun uji Dingling digantikan desain 9 stasiun latih dan 3 stasiun uji pada 16 Nov 2026.
- **Referensi:** [1] Cui dkk. 2023; [2] Hewamalage dkk. 2023; [3] Hua dkk. 2024; [4] Kapoor dan Narayanan 2023; [5] Lones 2024 (detail dan status verifikasi ada di `Proposal/Catatan Verifikasi Referensi.md`).

## Tahap 2. EDA dan praproses

Semua angka berasal dari eksekusi `Notebook/Peramalan PM2.5 Beijing 24 Jam ke Depan.ipynb` pada 9 stasiun latih dan **hanya memakai data latih**, kecuali disebut lain. *Notebook* dijalankan penuh 21 Nov 2026 di lingkungan lokal dan di Colab, tanpa *error*. Angka sama.

Keluaran *notebook*: delapan grafik di `Hasil/Gambar/`, enam tabel di `Hasil/Tabel/` (dua EDA, tiga dasar keputusan, satu *baseline*; `t2_tabel_transfer.csv` adalah sisa pilot), dan fitur siap pakai (latih dan uji) di `Data/Data Olahan/` (tidak ikut di repo, dibuat dengan menjalankan *notebook*). Berkas fitur uji hanya disimpan, tidak dibuka untuk analisis.

- **Pembagian waktu:** data uji dimulai 2016-05-12 19:00 (20% jam terakhir), disisihkan sebelum eksplorasi dan tidak dibuka. Data latih seluruh stasiun 336.612 baris (80%).
- **Sebaran PM2.5:** median 57, rata-rata 81,1, miring ke kanan (*skewness* 1,95). Galat besar saat episode polusi tinggi akan mendominasi RMSE.
- **Nilai ekstrem (9 stasiun latih, data latih):** 531 jam-stasiun di atas 500, 23 di atas 700, 1 di atas 900, 1 bernilai tepat 999. Pada 17 jam dengan PM2.5 di atas 700 di suatu stasiun, median 7 dari 9 stasiun ikut di atas 300, jadi lonjakan itu terjadi serempak dan sejalan dengan keputusan mempertahankan nilai ekstrem. Belum ada bukti batas alat ukur.
- **Pola waktu:** rata-rata tertinggi bulan Desember (99), terendah Agustus (57). Per jam, tertinggi pukul 21.00 (90), terendah pukul 16.00 (75).
- **Nilai hilang per kolom (data latih 9 stasiun):** ada di setiap kolom sensor, dari 0,04% (kolom cuaca: suhu, tekanan, titik embun, hujan, kecepatan angin) dan 0,16% (arah angin) sampai 5,22% (CO). Fitur kosong diisi median data latih, baris yang targetnya kosong dibuang.
- **Nilai hilang PM2.5:** 2,16% pada data latih 9 stasiun, dalam 1.730 rentang nilai hilang berturut-turut. Median rentang 1 jam, terpanjang 343 jam, dan 22 rentang lebih dari 24 jam. Rentang sampai 3 jam mencakup 87% dari seluruh rentang tetapi hanya 39% jam yang hilang.
- **Korelasi dengan PM2.5 24 jam kemudian:** PM2.5 sekarang 0,40, NO2 0,35, CO 0,34, PM10 0,34. Korelasi PM2.5 dengan nilai sebelumnya turun dari 0,40 (24 jam) ke 0,14 (48 jam) dan 0,05 (72 jam), sehingga *lag* lebih dari dua hari hampir tidak informatif.
- **Antarstasiun (rata-rata PM2.5 data latih):** Dingling 67,0, Huairou 71,0, Tiantan 82,2, Dongsi 85,7. Rata-rata yang berbeda belum membuktikan stasiun itu paling sulit diprediksi (lihat bagian stasiun uji di bawah).
- **Fitur dan target:** target PM2.5 pada jam t+24, 29 fitur yang hanya memakai data sampai jam t (kondisi sekarang, *lag* 1 sampai 48 jam, *rolling mean* 6, 24, 72 jam, kalender, arah angin). Baris latih 246.798 (9 stasiun), baris uji 82.151 (61.686 dari stasiun latih dan 20.465 dari stasiun uji; disimpan, tidak dibuka).
- **Penutupan celah kebocoran:** baris latih yang targetnya jatuh di periode uji (24 jam terakhir) dibuang.
- **Nilai hilang pada fitur (keputusan 15 Nov 2026: tanpa *forward fill*):** target yang hilang dibuang, fitur hilang diisi median di dalam *pipeline* per *fold*. Interpolasi tidak dipakai karena melihat nilai sesudahnya. Pada berkas latih, 23 dari 29 fitur masih punya sel kosong, tertinggi `CO` 4,88% (persentase pada berkas latih sesudah pemotongan baris, berbeda dari 5,22% pada seluruh data latih).
- **Dasar keputusan *forward fill*:** pengisian 0, 1, 3, 6, 12, dan 24 jam dibandingkan pada 5 *fold* data latih 9 stasiun (`TimeSeriesSplit(gap=24)`, hanya Ridge). RMSE rata-rata 73,16 sampai 73,23, selisih terbesar dari tanpa pengisian 0,07, sedangkan simpangan baku antar *fold* sekitar 19,6 sampai 19,8. Selisihnya jauh di bawah simpangan antar *fold*, jadi tidak ada bukti pengisian membantu, dan dipilih yang paling sederhana (tanpa *forward fill*). Analisis ada di *notebook* bagian 3.5 (tabel `Hasil/Tabel/t2_tabel_ffill.csv`). Perbandingan memakai model Ridge saja, jadi belum menunjukkan apakah model lain bereaksi sama.
- **Stasiun uji: Dingling, Wanliu, Shunyi (ditetapkan 16 Nov 2026).** Dasarnya jarak Wasserstein PM2.5 terhadap gabungan 11 stasiun lain, hanya dari data sebelum batas waktu: Dingling 14,4 (urutan 1, rata-rata 67,0), Wanliu 5,0 (urutan 6), Shunyi 0,9 (urutan 12). Pada versi pilot (latih di Tiantan, validasi di stasiun lain), biaya transfer semua stasiun kecil dan Dingling **tidak terbukti paling sulit**, jadi hasil di data uji nanti dilaporkan apa adanya. Perhitungan pilot itu ada di riwayat git (bagian 3.5 sebelum 16 Nov 2026), dan `t2_tabel_transfer.csv` adalah sisa pilot.
- **Belum dikerjakan:** nama berkas untuk dikumpulkan (`D082261018_Muhammad Alif Qadri_ProyekML.ipynb`). Di repo, *notebook* bernama "Peramalan PM2.5 Beijing 24 Jam ke Depan" (1 Des 2026).

## Tahap 3. Skema validasi

- **Pembagian:** data dibagi secara berurutan tanpa diacak untuk mempertahankan urutan waktu dan mencegah kebocoran informasi masa depan. Uji = 20% data terakhir (mulai 2016-05-12 19:00, dibuka satu kali di akhir). Pemilihan model dan *tuning* memakai `TimeSeriesSplit(n_splits=5, gap=24)` pada data latih.
- ***Gap* 24 jam (`gap=24`):** target sebuah baris adalah PM2.5 24 jam sesudahnya. Tanpa *gap*, target baris latih terakhir pada tiap *fold* jatuh di periode validasi, padahal nilai itu juga muncul sebagai fitur *lag* di data validasi. Kebocoran ini ditemukan 15 Nov 2026 saat pemeriksaan ulang dan ditutup. Pengecekannya ada di *notebook* (`assert` di Tahap 3 dan 4.1).
- **Alasan tiap pilihan** (*notebook* Tahap 3): data berurutan waktu sehingga tidak boleh diacak, jendela latih melebar meniru pemakaian nyata, 5 *fold* mengikuti contoh panduan dan bergantian mencakup musim dingin (*fold* 1, 3, 5) dan musim hangat (*fold* 2, 4), dan data uji dibuka satu kali. *Notebook* juga memuat tabel risiko kebocoran beserta penjagaannya.
- **Keterbatasan** (bagian ini dibuang dari *notebook* pada 1 Des 2026): lima *fold* sedikit dan simpangan baku RMSE antar *fold* besar, periode uji hanya sekitar 9,5 bulan (tanpa Maret sampai awal Mei), hanya satu pembagian uji, uji stasiun lain memakai periode yang sama dengan uji utama, dan penyebab perbedaan skor antar *fold* belum diuji.
- **Keterbukaan:** statistik ringkas periode uji pernah terlihat (profil awal 7 Nov di dokumen konteks, dan ringkasan berkas fitur uji saat pemeriksaan 15 Nov). Tidak dipakai untuk memilih fitur, model, atau pengaturan, tetapi perlu diakui di bagian keterbatasan laporan.
- **Lima *fold*:** validasi berturut-turut 2013-09-11 sampai 2014-03-25, 2014-03-25 sampai 2014-10-05, 2014-10-05 sampai 2015-04-18, 2015-04-18 sampai 2015-10-30, dan 2015-10-30 sampai 2016-05-11. Tiap *fold* melatih dengan masa lalu dan memvalidasi dengan periode sesudahnya.

## Tahap 4. *Baseline*

Validasi 5 *fold* pada data latih 9 stasiun, tanpa menyentuh data uji. Baris validasi yang PM2.5 jam *t*-nya kosong (3.625 dari 205.459) dibuang karena *naive forecast* tidak bisa memprediksi tanpa nilai itu.

| Model | RMSE rata-rata ± sd | MAE rata-rata ± sd |
|---|---|---|
| *Naive forecast* (PM2.5 jam *t+24* = PM2.5 jam *t*) | 86,82 ± 24,70 | 59,39 ± 16,53 |

- RMSE per *fold* (101,7 / 62,2 / 103,6 / 57,7 / 108,8) naik turun mengikuti periode: sekitar 100 pada musim dingin (*fold* 1, 3, dan 5) dan sekitar 60 pada musim hangat (*fold* 2 dan 4). Simpangan baku yang besar kemungkinan berasal dari beda periode antar *fold* (belum diuji penyebabnya).
- MAE 59,39 yang jauh lebih rendah daripada RMSE 86,82 mengindikasikan sejumlah galat ekstrem yang mendorong RMSE naik. Pada seluruh data latih, 5% galat terbesar menyumbang 48,7% jumlah kuadrat galat tetapi hanya 22,1% galat mutlak.
- **Kriteria keberhasilan model lanjutan [Usulan]:** RMSE lebih rendah daripada *baseline* pada setiap *fold* validasi, bukan sekadar mengungguli rata-rata 86,82.
- Ini hasil validasi data latih, bukan data uji. Skor uji dibuka satu kali di akhir.

## Tahap 5. Model lanjutan, pembanding, dan *tuning* (22 sampai 24 Nov 2026)

### Dua model yang dipakai

**Ridge** adalah model linear: ia memberi bobot pada tiap fitur lalu menjumlahkannya menjadi prediksi, sambil menahan agar nilai bobot tidak membengkak terlalu besar. Kekuatan penahan itu diatur oleh parameter `alpha`, sebagai "rem"-nya.

***Random forest* (RF)** adalah kumpulan pohon keputusan (100 pohon di proyek ini) yang masing-masing dilatih pada sampel data dan subset fitur yang diacak, lalu hasil prediksinya dirata-ratakan. Pohon keputusan mampu menangkap pola nonlinear yang rumit, tetapi prediksinya tidak bisa melampaui rentang nilai target yang pernah dilihat selama pelatihan.

### Mengapa keduanya, dan apa yang dibandingkan

Target proyek adalah PM2.5 24 jam ke depan pada deret waktu per jam. Pemilihan model mengikuti sifat data tersebut, sebagai dugaan yang diuji oleh perbandingan di bawah, bukan sebagai hasil yang sudah terbukti.

* **Ridge.** PM2.5 sangat bergantung pada nilainya sendiri beberapa jam dan hari sebelumnya, dan *naive forecast* yang hanya memakai nilai jam t sudah memberi patokan RMSE 86,82. Hubungan antara PM2.5 pada t+24 dan fitur *lag* serta rata-rata bergulir kemungkinan besar dekat dengan linear. Fitur-fitur itu juga saling berkorelasi kuat (*lag* 1, 2, 3, rata-rata 6 jam, rata-rata 24 jam), dan penalti L2 pada Ridge dirancang untuk menstabilkan koefisien pada kondisi ini. Ridge karenanya menjadi model terlatih yang paling relevan dengan struktur fitur proyek ini.
* ***Random forest*.** Proses fisik yang membentuk PM2.5 tidak linear: angin kencang membersihkan polutan hanya di atas ambang tertentu, efek arah angin bergantung pada kelembapan dan suhu, dan polutan menumpuk saat angin lemah. Pohon menangkap ambang dan interaksi seperti ini tanpa direkayasa lebih dulu. RF juga relevan dengan tantangan pergeseran distribusi: prediksi pohon dibatasi oleh rentang target di data latih, sedangkan model linear dapat mengekstrapolasi, sehingga keduanya bisa berperilaku berbeda di stasiun uji yang konsentrasinya bergeser.
* **Bukti awal dari data latih (ilustrasi dalam sampel, bukan hasil model).** Pada satu fitur, titik embun, PM2.5 jam t+24 berpola naik lalu turun, tetapi titik individu tersebar lebar: RMSE dalam sampel 80,44 untuk garis lurus dan 79,00 untuk pohon bertangga. Pada dua fitur (kecepatan angin dan titik embun), membiarkan keduanya berinteraksi hanya menurunkan RMSE dalam sampel dari 78,33 ke 78,01. Jadi pola nonlinear ada, tetapi pada ilustrasi ini sumbangannya kecil. Angka dihitung oleh `Presentasi/Presentasi Tahap 1-4/Skrip/bangun_data_slide6.py` dari data latih saja.
* **Yang dibandingkan.** Apakah hubungan nonlinear memberi keuntungan dibanding model linear pada horizon 24 jam. RF tidak harus lebih baik, dan hasil seri atau kalah tetap menjadi bahan evaluasi.
* **Perlakuan dibuat sama:** fitur F1 (29 fitur awal), objek *fold* yang sama (`TimeSeriesSplit(n_splits=5, gap=24)` pada jam unik data latih 9 stasiun), baris validasi sama dengan *naive*, imputer median dan *scaler* hanya belajar dari data latih tiap *fold*. **Data uji tidak dibuka.**

### *Tuning*

*Grid* dan aturan pemilihan ditulis sebelum hasil dilihat, dan *grid* tidak diperluas setelahnya. Pemilihan memakai RMSE rata-rata 5 *fold* terendah.

| Model | Hiperparameter yang disetel | Nilai yang dicoba | Konfigurasi |
|---|---|---|---|
| Ridge | `alpha` | 0,1; 1; 10; 100; 1000 | 5 |
| *Random forest* | `min_samples_leaf` dan `max_features` | 10; 50; 200 dan 0,33; 0,6 | 6 |

Parameter RF yang dikunci: `n_estimators=100`, `max_depth=None`, `max_samples=0,5`, `bootstrap=True`, `random_state=42`. Terpilih Ridge `alpha=1000` dan RF `min_samples_leaf=200`, `max_features=0,33`.

### Hasil

| Model | RMSE rata-rata ± sd | MAE rata-rata ± sd | Perbaikan RMSE vs *naive* | *Fold* lebih baik dari *naive* |
|---|---|---|---|---|
| *Naive forecast* | 86,82 ± 24,70 | 59,39 ± 16,53 | n/a | n/a |
| Ridge `alpha=1000` | 72,83 ± 19,38 | 54,51 ± 13,00 | 16,1% | 5 dari 5 |
| *Random forest* (`min_samples_leaf=200`, `max_features=0,33`) | 72,91 ± 19,40 | 54,38 ± 13,32 | 16,0% | 5 dari 5 |

* **Keduanya mengalahkan *naive* di kelima *fold*.** RMSE turun sekitar 14 (sekitar 16%) dan MAE turun sekitar 5 (sekitar 8%).
* **Ridge dan RF tidak terbedakan.** Pada rata-rata lima *fold*, Ridge (72,83) sedikit lebih rendah daripada RF (72,91). Selisih RMSE berpasangan (RF dikurangi Ridge) rata-rata 0,08 dengan sd 1,15, dan RF lebih baik di 3 dari 5 *fold*. Rentang RMSE antar *seed* RF (42 sampai 45) hanya 0,09. Tidak ada klaim bahwa salah satunya lebih baik.
* **Ridge tidak peka terhadap `alpha`, RF lebih peka.** Ridge: RMSE 72,94 pada `alpha` 0,1 sampai 10, 72,93 pada 100, 72,83 pada 1000. RF: 72,91 sampai 75,79 antar konfigurasi, turun saat `min_samples_leaf` membesar dan `max_features` mengecil.
* **Keterbatasan.** Optimum Ridge (`alpha=1000`) dan RF (`min_samples_leaf=200`, `max_features=0,33`) berada di tepi *grid*, sehingga belum tentu yang terbaik. Konfigurasi dipilih pada lima *fold* yang sama, sehingga skornya optimistis. Eksperimen lama 22 Nov yang memuat RF pernah dilihat, jadi *tuning* RF tidak sepenuhnya buta. Konfigurasi belum dibekukan dan data uji belum dibuka.

![RMSE tiap fold untuk naive dan Ridge](../Hasil/Gambar/t5_01_ridge_per_fold.png)

![RMSE validasi silang Ridge untuk berbagai nilai alpha](../Hasil/Gambar/t5_03_tuning_ridge.png)

![RMSE validasi silang RF untuk berbagai min_samples_leaf](../Hasil/Gambar/t5_04_tuning_rf.png)

![RMSE tiap fold untuk naive, Ridge, dan random forest](../Hasil/Gambar/t5_05_ridge_vs_rf_per_fold.png)

Rincian lengkap: `Laporan/Tabel Hasil Percobaan Tahap 5.md` (tabel 14 konfigurasi) dan berkas CSV di `Hasil/Tabel/` (`t5_tabel_*`).

## Tahap 6. Evaluasi dan diagnosis (29 Nov 2026)

**Evaluasi final.** Konfigurasi dibekukan di *commit* `f3b811f`, lalu data uji dibuka satu kali (tercatat di `log_pembukaan_data_uji.csv`). Ridge model final, *random forest* pembanding, *naive* acuan. Skor pertama, tidak disetel ulang.

| Model (12 stasiun, 80.704 baris) | RMSE | MAE | RMSE rata-rata antar stasiun ± sd |
|---|---|---|---|
| *Naive* | 88,16 | 57,59 | 87,84 ± 8,26 |
| **Ridge (final)** | **72,27** | **50,46** | 71,97 ± 7,16 |
| RF (pembanding) | 71,72 | 49,11 | 71,41 ± 7,21 |

![RMSE data uji per stasiun untuk naive, Ridge, dan random forest: Ridge lebih rendah dari naive di semua 12 stasiun](../Hasil/Gambar/t7_01_rmse_uji_per_stasiun.png)

* Ridge mengalahkan *naive* di semua 12 stasiun (perbaikan RMSE 18,0%). Skor dekat dengan CV (72,83 ± 19,38), tetapi RMSE antar *fold* CV berkisar 50 sampai 93 dan periode uji hanya sekitar 9,5 bulan, jadi ini bukan bukti stabilitas lintas musim. Sd antar stasiun bukan ketidakpastian antar periode.
* Tidak terlihat biaya pergeseran stasiun: perbaikan terhadap *naive* di 3 stasiun uji 18,7%, di 9 stasiun latih 17,8% (tiga stasiun, satu periode). Per kelompok: 9 stasiun latih RMSE 73,66 dan MAE 51,23, 3 stasiun uji RMSE 67,88 dan MAE 48,13.
* RF sedikit lebih rendah (selisih RMSE 0,55 atau 0,8%, MAE 1,35), jauh di bawah sd antar *fold* dan stasiun saling berkorelasi. RF lebih kecil di 11 dari 12 stasiun (RMSE) dan 12 dari 12 (MAE), jadi nyaris sama, bukan identik. Penyebab yang diduga (tanpa prakiraan cuaca 24 jam, fitur historis terbentur batas informasi yang sama) belum diuji. Model final tetap Ridge karena lebih sederhana (aturan ditulis sebelum data uji dibuka) dan tidak diubah oleh skor uji. Waktu latih seluruh data latih: Ridge 0,039 detik, RF 14,0 detik (2 inti CPU, bergantung pada mesin).

![Learning curve RMSE latih dan validasi untuk Ridge dan random forest: kurva datar sejak 50 persen data dan celah kecil](../Hasil/Gambar/t6_02_learning_curve.png)

**Diagnosis (*learning curve*, 5 *fold* validasi).** Kurva datar sejak 50 persen data (Ridge 74,22 menjadi 72,83, penurunan 1,39 dengan sd selisih 1,60) dan celah latih dengan validasi kecil (0,08). RMSE latih Ridge sendiri 66,97 dan validasi hanya sekitar 10 persen di bawah tebakan rata-rata latih (81,12). Kurva RF tidak identik: galat validasinya hampir sama (72,91), tetapi selisih latih dan validasinya 14,35 (Ridge 5,86). Kesimpulan: cenderung *underfitting* atau keterbatasan informasi fitur pada horizon 24 jam, bukan *overfitting* (keyakinan sedang, keduanya tidak bisa dipisahkan dari kurva).

**Percobaan tambahan (versi *notebook* sebelum 1 Des 2026, tabel `t6_tabel_percobaan_*`).** Empat kandidat memperbaiki *underestimation* di rentang tinggi, tidak ada yang lolos aturan keputusan: menaikkan *recall* episode tinggi hanya dengan membayar RMSE (misalnya 72,83 menjadi 77,67) dan alarm palsu. Dilaporkan sebagai keterbatasan. Poin batasan puncak polusi ini dilepas dari Slide 7 pada 1 Des 2026 (analisisnya tetap ada di sini dan di notebook).

Tabel dan gambar: `Hasil/Tabel/t6_*` dan `t7_*`, `Hasil/Gambar/t6_02_learning_curve.png` dan `t7_01_rmse_uji_per_stasiun.png`. Berkas uji dibuka satu kali di Tahap 6. Pemakaian kedua (30 Nov 2026) hanya untuk kepentingan fitur Tahap 7, sebagai pengecualian protokol yang disetujui penulis (lihat bagian berikut).

## Tahap 7. Analisis kesalahan dan etika (30 Nov 2026)

**Kepentingan fitur (*permutation importance*, data uji, Ridge tidak dilatih ulang).** Pengecualian protokol disetujui penulis 30 Nov 2026 dan tercatat sebagai baris kedua di log pembukaan data uji (konfigurasi sama, RMSE dasar 72,27 cocok dengan Tahap 6). Fitur diacak per kelompok karena fitur *lag* berkorelasi. Kenaikan RMSE bila kelompok diacak: polutan dan cuaca jam t (11 fitur) 13,33; kalender (6) 1,34; rata-rata bergulir PM2.5 (3) 0,41; *lag* PM2.5 (7) 0,37; arah angin (2) 0,30 (sd antar pengulangan 0,01 sampai 0,08).
* Dugaan yang ditulis sebelum dijalankan hanya sebagian benar: kelompok yang memuat PM2.5 jam t memang paling penting, tetapi kalender lebih penting daripada *lag* dan rata-rata bergulir, bukan paling kecil.
* Kemungkinan sebabnya (belum diuji): *lag* dan rata-rata bergulir sebagian digantikan PM2.5 jam t yang masih utuh saat kelompok itu diacak sendirian, sehingga nilainya tampak kecil. Jadi kecilnya *lag* tidak berarti PM2.5 masa lalu tidak berguna.
* Kriteria "lebih dari 2 sd antar pengulangan" lolos untuk semua kelompok, jadi tidak membedakan. Yang dibaca adalah besar kenaikannya. Hasil tidak dipakai memilih atau membuang fitur.
* Nama stasiun bukan fitur model (29 fitur tidak memuat kolom `stasiun`), relevan untuk pertanyaan etis 3.
Tabel: `Hasil/Tabel/t7_tabel_kepentingan_fitur.csv`.

**Analisis kesalahan** (dari `t7_prediksi_uji.csv`, tanpa membuka berkas uji).
* **Kesalahan menumpuk di episode polusi tinggi dan musim dingin.** RMSE Ridge 106,2 di musim dingin dan 39,0 di musim panas. 10% galat terbesar menyumbang 63,8% jumlah kuadrat galat, 74% di antaranya di musim dingin (musim dingin hanya 31% data), rata-rata PM2.5 aktualnya 203 (sisanya 65), dan 65% terlalu rendah (sisanya 38%).
* **Per jam dan per stasiun jauh lebih rata:** RMSE 65,4 (jam 9) sampai 80,9 (jam 2), dan 58,6 sampai 80,5 antar stasiun. Stasiun uji dan stasiun latih sejajar (lihat 07).
* **Kalibrasi baik, sebaran lebar.** Per kelompok prediksi, rata-rata aktual dekat prediksi (prediksi 101 sampai 150 dengan aktual 122,8). Masalahnya sebaran sangat lebar dan Ridge jarang memprediksi tinggi: hanya 901 jam diprediksi di atas 200, sedangkan 3.660 jam aktualnya di atas 250.
* **Di puncak, *naive* lebih baik dari Ridge.** Jam aktual di atas 250 terdeteksi 1,2% oleh Ridge dan 36,3% oleh *naive*; di atas 150, 22,8% dan 46,9%. RMSE di rentang di atas 250: Ridge 222,2, *naive* 190,7. Keunggulan Ridge atas *naive* (18,0% secara keseluruhan) berasal dari rentang rendah dan menengah.
* **Musim semi** (5.134 baris, 12 sampai 31 Mei 2016): *naive* 35,6 sedikit lebih baik dari Ridge 38,5. Terlalu sedikit untuk ditafsirkan.
* **Fitur penting** (7.1): kelompok polutan dan cuaca jam t jauh paling berpengaruh (kenaikan RMSE 13,33), lalu kalender (1,34). Masuk akal secara domain karena PM2.5 jam t sangat menentukan PM2.5 besok. *Lag* tampak kecil karena sebagian digantikan PM2.5 jam t (dugaan, belum diuji).

![Aktual dan residual terhadap prediksi Ridge pada data uji](../Hasil/Gambar/t7_02_residual.png)

**Etika dan keterbatasan** (disusun mengikuti enam poin slide 8; angka dari `t7_tabel_per_stasiun.csv` dan `t7_prediksi_uji.csv`).
1. **Keadilan antar wilayah (kinerja per kelompok).** RMSE Ridge per stasiun 58,6 (Dingling) sampai 80,5 (Dongsi), dan stasiun perkotaan padat (Dongsi, Wanshouxigong, sekitar 80) lebih tinggi daripada stasiun pinggiran (Dingling, Huairou, 58,6 sampai 61,8). RMSE per stasiun berkorelasi 0,98 dengan rata-rata PM2.5 stasiun (12 titik), jadi selisih absolut sebagian besar mengikuti tingkat polusi. Perbaikan terhadap *naive* merata, 16,5% sampai 19,9%. Pengelompokan perkotaan dan pinggiran adalah penilaian penulis, bukan atribut dari data. Data tidak memuat atribut pribadi, jadi kelompok yang dibandingkan adalah wilayah (stasiun), musim, dan jam.
2. **Pihak yang dirugikan dan besar kerugiannya.** Warga yang bergantung pada peringatan, terutama kelompok rentan (anak-anak, lansia, penderita gangguan pernapasan) dan petugas kesehatan di area padat, bila model menebak terlalu rendah saat polusi tinggi (negatif palsu). Besarnya: Ridge hanya mendeteksi 1,2% jam di atas 250 dan 22,8% jam di atas 150, dan rata-rata prediksi di jam di atas 250 adalah 147 lawan aktual 349. Penentuan kelompok rentan adalah penalaran penulis, kerugian kesehatan tidak diukur di proyek ini.
3. **Fitur sensitif dan proksi diskriminasi.** Model memakai 29 fitur (polutan, cuaca, *lag*, rata-rata bergulir, kalender) tanpa nama stasiun, koordinat, atau data demografi. Risiko tidak langsung: bila peringatan hanya difokuskan atau justru mengabaikan wilayah tertentu, identitas stasiun bisa menjadi proksi sosial ekonomi. Deteksi lonjakan di atas 150 per stasiun berkisar 8,7% sampai 29,4% dan terendah di stasiun pinggiran (Dingling 8,7%, Huairou 8,9%, Changping 12,1%). Jadi risiko tidak hanya di area padat. Sebabnya belum diperiksa.
4. **Tata cara penggunaan (usulan, belum diuji).** Model tidak dipakai sebagai peringatan otomatis penuh karena lemah di lonjakan ekstrem. Usulan penulis: alat bantu keputusan bagi ahli meteorologi dan otoritas lingkungan yang memadukannya dengan prakiraan cuaca sinoptik sebelum peringatan publik terbit, menampilkan rentang ketidakpastian, dan memakai nilai PM2.5 terkini sebagai pembanding untuk puncak (*naive* mendeteksi lebih banyak). Usulan ini bukan hasil uji dan belum dicoba di lapangan.

**Yang tidak dianalisis.** Jam transisi cuaca mendadak tidak dianalisis karena tidak ada fitur atau label peralihan cuaca. RMSE per jam relatif rata (65,4 sampai 80,9), sedangkan pola yang terukur adalah musim dingin. Pernyataan "galat rendah pada kondisi normal" hanya berlaku untuk rentang menengah (RMSE 30,2 sampai 32,5 di 36 sampai 115 dan 49,4 di 116 sampai 150); rentang terendah (35 ke bawah) memiliki RMSE 65,0 karena ditebak terlalu tinggi.

**Keterbatasan.** Satu periode uji (sekitar 9,5 bulan, tanpa Maret sampai awal Mei), 3 stasiun uji, nilai terbaik *tuning* ada di tepi *grid*, diagnosis kurva belajar tidak bisa memisahkan *underfitting* dari batas informasi, upaya memperbaiki puncak tidak berhasil, dan kepentingan fitur dihitung di data uji sebagai pengecualian protokol.

Tabel: `Hasil/Tabel/t7_tabel_galat_*.csv`, `t7_tabel_profil_salah_besar.csv`, `t7_tabel_kalibrasi_uji.csv`, `t7_tabel_per_stasiun.csv`. Gambar: `Hasil/Gambar/t7_02_residual.png`.
