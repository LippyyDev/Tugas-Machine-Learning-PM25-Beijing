# Protokol Evaluasi Data Uji

Status: **disetujui penulis (29 Nov 2026), dengan satu pengecualian untuk Tahap 7 (30 Nov 2026).** Direvisi 16 Nov 2026 mengikuti desain 9 stasiun latih dan 3 stasiun uji (lihat `Konteks/Konteks Proyek ML PM25.md` bagian 10.1 butir 4 dan 5). Isi yang bertanda [Panduan] bersumber dari panduan dosen (lihat `Konteks/Konteks Proyek ML PM25.md`, Tahap 6 dan daftar periksa). Selain itu, semua butir adalah usulan Claude yang sudah disetujui penulis pada 29 Nov 2026.

Tujuan: membuat pembukaan data uji terjadi satu kali dengan aturan yang sudah ditulis sebelum skor uji terlihat, sehingga hasil uji tidak ikut menentukan model.

## Apa yang dijaga

| Butir | Isi | Sumber |
|---|---|---|
| Data uji | 20% periode terakhir (mulai 2016-05-12 19:00, batas sama untuk semua stasiun) dari 12 stasiun: 9 stasiun latih dan 3 stasiun uji (Dingling, Wanliu, Shunyi, ditetapkan penulis 16 Nov 2026 dengan dasar aturan di *notebook* 2.2). Berkas fitur uji hasil pilot Tiantan sudah dihapus (16 Nov 2026). Desain ini memakai satu berkas `fitur_uji.csv` dengan kolom `kelompok_uji`, dibuat saat *notebook* dijalankan lagi | Pembagian 80/20 dan satu kali buka: [Panduan]. Desain 9/3: keputusan penulis 16 Nov 2026 |
| Satu kali buka | Setelah model final dipilih dari validasi silang, data uji dibuka satu kali | [Panduan] |
| Skor uji jauh lebih buruk dari skor validasi | Jangan menyetel ulang. Laporkan dan analisis selisihnya | [Panduan] |

## Aturan yang diusulkan [Usulan]

1. **Pembekuan sebelum buka.** Kode model final, daftar fitur, hiperparameter, dan praproses di-*commit* lebih dulu. *Hash* *commit* itu dicatat di log (kolom `alasan`) saat pembukaan.
2. **Aturan pemilihan model (ditulis sekarang, sebelum ada model kandidat selain *baseline*).**
   * Dasar pemilihan hanya rata-rata RMSE validasi silang 5 *fold* (`TimeSeriesSplit(n_splits=5, gap=24)`) pada data latih 9 stasiun (*fold* dari stempel waktu unik, `gap` 24 jam per jam).
   * Bila selisih rata-rata RMSE dua model lebih kecil dari satu simpangan baku antar *fold* (pada data latih 9 stasiun, simpangan baku RMSE antar *fold* 24,70 untuk *naive* dan sekitar 19,4 untuk Ridge dan *random forest*), keduanya dianggap tidak terbedakan, dan yang lebih sederhana dipilih. Ambang satu simpangan baku adalah usulan, bukan aturan baku.
   * Model final harus lebih baik dari *naive forecast* di validasi. Bila tidak, laporkan apa adanya, jangan ganti metrik.
3. **Metrik yang dilaporkan.** RMSE sebagai metrik utama dan MAE sebagai pendamping (arah panduan, lihat berkas konteks). Dilaporkan terpisah untuk 9 stasiun latih dan 3 stasiun uji (per stasiun dan rata-rata), beserta *naive forecast* pada periode uji yang sama.
4. **Satu kali buka lewat `buka_data_uji()`** di *notebook* bagian 3.3. Prediksi uji disimpan ke berkas pada pembukaan pertama. Analisis kesalahan (Tahap 7) memakai prediksi tersimpan itu, bukan membuka berkas uji lagi. **Satu pengecualian ditetapkan penulis 30 Nov 2026** (bagian di bawah).
5. **Bila skor uji buruk.** Skor pertama dilaporkan. Boleh ditambahkan analisis penyebab (misalnya pergeseran musim atau distribusi), tetapi tanpa melatih ulang untuk memperbaiki skor.
6. **Pembukaan 3 stasiun uji** memakai model yang sama, tanpa dilatih ulang pada stasiun itu, dan dicatat di log dalam satu pembukaan `fitur_uji.csv` (12 stasiun sekaligus, kolom `kelompok_uji` memisahkan 9 stasiun latih dan 3 stasiun uji; diselaraskan 29 Nov 2026). Stasiun uji tidak boleh dipakai untuk latih, *tuning*, imputasi, *scaling*, atau pemilihan fitur, dan harus ditetapkan sebelum periode uji dibuka.
7. **Keterbukaan.** Dua hal sudah tercatat di `Laporan/Ringkasan Hasil Per Tahapan.md`: statistik ringkas periode uji pernah terlihat (profil awal 7 Nov dan ringkasan berkas fitur uji 15 Nov), dan tidak dipakai untuk keputusan apa pun.

## Keputusan penulis 29 Nov 2026

1. **Protokol ini disetujui.**
2. **Data uji dibuka satu kali untuk dua model: Ridge dan *random forest*, dengan *naive forecast* tetap sebagai acuan** (tidak dilatih, hanya dihitung pada periode uji yang sama). Syarat yang ditulis di sini sebelum data uji dibuka: pemilihan model final **tetap Ridge** (aturan butir 2, selisih di bawah satu sd dianggap tidak terbedakan, pilih yang lebih sederhana) dan **tidak berubah oleh skor uji**. Skor uji RF dilaporkan sebagai pembanding, bukan dasar memilih. Konfigurasi di `buka_data_uji()` memuat kedua model dalam satu *hash*.
3. **Perbaikan *underestimation* di rentang tinggi sudah dicoba** (percobaan di versi *notebook* sebelum 1 Des 2026, data validasi, tabel `t6_tabel_percobaan_*`). Tidak ada dari empat kandidat yang memenuhi aturan keputusan, jadi model tetap Ridge `alpha=1000`. Hasil dilaporkan sebagai temuan diagnosis.
4. ***Grid* tidak diperluas.** Optimum di tepi *grid* (Ridge dan RF) dilaporkan sebagai keterbatasan.
5. **Fokus laporan pada RMSE dan MAE, model utama tetap Ridge `alpha=1000`.** *Recall* dan alarm palsu di percobaan itu hanya catatan diagnosis.

## Pengecualian 30 Nov 2026 (Tahap 7)

Keputusan penulis: kepentingan fitur (*permutation importance*) di Tahap 7 dihitung pada **data uji**, mengikuti kode contoh di panduan (`permutation_importance(final, X_test, y_test, ...)`). Karena itu `fitur_uji.csv` dibaca satu kali lagi, hanya untuk analisis ini. Batasnya:

1. **Hanya untuk kepentingan fitur** model Ridge `alpha=1000`. Analisis kesalahan lain (per jam, musim, stasiun, rentang konsentrasi, residual) tetap memakai `t7_prediksi_uji.csv`.
2. **Konfigurasi model sama persis** dengan yang dibekukan (*hash* konfigurasi sama dengan baris log pertama). `buka_data_uji()` menolak bila konfigurasi berbeda.
3. **Model tidak dilatih ulang dan tidak diubah** berdasarkan hasil ini. Hasil kepentingan fitur tidak dipakai untuk memilih atau membuang fitur.
4. **Tercatat di log.** Pemakaian kedua ditambahkan sebagai satu baris baru di `Hasil/Tabel/log_pembukaan_data_uji.csv` dengan alasan yang menyebut pengecualian ini, sehingga log menunjukkan dua pemakaian, bukan satu.
5. **Alasan.** Panduan memberi contoh di data uji, dan dokumentasi *scikit-learn* serta buku Molnar menyarankan data yang tidak dipakai melatih. Risiko yang diakui: ini bukan lagi "satu kali buka" mutlak. Dampaknya pada skor uji nol karena tidak ada skor yang dihitung ulang atau dipakai mengubah keputusan.
6. Aturan membaca hasil ditulis di *notebook* sebelum sel dijalankan.

## Yang bisa dan tidak bisa dibuktikan oleh penjaga

Bisa:
* Pembukaan pertama tercatat dengan waktu, *hash* berkas, dan *hash* konfigurasi.
* Konfigurasi berbeda dari yang tercatat membuat `buka_data_uji()` menolak membaca.
* Membaca ulang dengan konfigurasi sama tetap diizinkan, agar *notebook* bisa dijalankan ulang dari awal sesuai panduan.

Tidak bisa:
* Mencegah orang yang menghapus baris log, mengubah fungsi, atau membaca berkas CSV langsung dengan cara lain.
* Membuktikan bahwa konfigurasi dipilih dari validasi dan bukan dari skor uji. Itu hanya bisa dilihat dari riwayat *commit* (konfigurasi harus sudah di-*commit* sebelum baris log pertama) dan dari kejujuran penulis.
* Membuktikan bahwa tidak ada yang pernah melihat data uji sebelum penjaga dipasang. Lihat butir 7 di atas.

## Daftar periksa sebelum membuka data uji

- [x] Konfigurasi model final sudah di-*commit* (bagian 6.2 *notebook*, 29 Nov 2026), dan *hash commit* dicatat otomatis di log oleh sel 6.4.
- [x] Aturan pemilihan (butir 2) diterapkan pada tabel validasi: selisih RMSE Ridge dan *random forest* 0,08, di bawah satu simpangan baku (sekitar 19,4), jadi yang lebih sederhana (Ridge) dipilih (bagian 6.2 *notebook*).
- [x] Persetujuan penulis atas protokol ini sudah ada (29 Nov 2026).
- [x] Tiga stasiun uji (Dingling, Wanliu, Shunyi) ditetapkan 16 Nov 2026 dengan aturan tertulis (jarak Wasserstein, data sebelum batas waktu), dan tidak masuk ke 9 stasiun latih (pemeriksaan desain di bagian 3.4 *notebook*).
- [x] `Hasil/Tabel/log_pembukaan_data_uji.csv` belum ada atau belum memuat berkas yang sama (dicek sebelum pembukaan, 29 Nov 2026).
- [x] Sebelum menutup: log di-*commit* bersama prediksi uji dan skor pertama (29 Nov 2026). Pembukaan tambahan 30 Nov 2026 (Tahap 7) juga tercatat di log.
