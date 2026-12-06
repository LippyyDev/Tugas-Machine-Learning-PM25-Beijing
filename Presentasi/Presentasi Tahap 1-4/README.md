# Presentasi Tahap 1 sampai 7 dan Kesimpulan

Slide web 10 halaman untuk Tahap 1 sampai 7, satu slide alur input sampai output (di antara skema validasi dan *baseline*), dan kesimpulan Tugas Proyek Individu Pembelajaran Mesin: peramalan PM2.5 Beijing 24 jam ke depan dengan validasi berurutan waktu. Penyaji: Muhammad Alif Qadri. Rencana durasi 20 menit (jumlah jatah di `INDEX.html`). Sumber isi: `Laporan/Penjelasan Proyek dan Alur Tahapan.md`.

## Cara pakai

Buka `INDEX.html` (daftar slide dan pratinjau) atau langsung `SLIDE1.html`. Slide memuat font dari Google Fonts dengan font cadangan sistem, jadi tetap terbaca tanpa internet.

| Aksi | Fungsi |
|---|---|
| Panah kiri atau kanan, Spasi, PageUp atau PageDown, klik tepi kiri atau kanan layar | Mundur atau maju |
| Kursor ke bawah layar | Kotak navigasi |
| `R` / `F` / `T` / `I` | Reset animasi / layar penuh / mode terang atau gelap / ke `INDEX.html` |
| `?step=N` di akhir alamat | Langsung ke langkah N (mulai dari 0) |

Maju di langkah terakhir pindah ke slide berikutnya, mundur di langkah pertama ke slide sebelumnya. Panggung tetap 1920 × 1080 dan diskalakan otomatis. Tema dan transisi tirai ada di `ASET/tema.css` dan `ASET/tema.js`. Aturan desain dan asal angka ada di `DESIGN.md`.

## Isi per slide

| No | Slide | Waktu | Langkah | Isi utama | Sumber di Penjelasan Proyek |
|---|---|---|---|---|---|
| 1 | Judul | 0,5 mnt | 1 | Judul "Peramalan PM2.5 Beijing 24 Jam ke Depan", tujuh tahap bernomor 01 sampai 07 dalam grid empat kolom dua baris, penyaji, NIM. Latar: animasi otomatis sekitar 36 detik (seluruh Tiongkok, zoom ke Beijing, 16 distrik, 12 gedung sensor dengan arus data menuju t + 24 jam, menyelam ke satu stasiun, atap dengan alat ukur dan perbandingan rambut dengan PM2.5, jalan berkabut dengan warga bermasker, sudut pandang warga, lalu kembali ke peta). Animasi berulang sendiri tiap sekitar 42 detik (memudar lalu mulai lagi) sehingga tidak diam saat menganggur, dan warna adegan sudah disesuaikan untuk tema terang dan gelap. Posisi stasiun perkiraan, adegan kota dan orang adalah ilustrasi, bukan data. Tombol R memutar ulang | |
| 2 | Tahap 1: rumusan masalah dan metrik | 1,5 | 6 | Animasi bergaya video 3D seperti slide 1: satu kamera kontinu terbang antar enam scene (pita deret waktu Tiantan, peta 12 stasiun, warga dan otoritas, jadwal aktivitas dan masker, pilar prediksi lawan kenyataan, batang MAE dan RMSE), satu scene per butir, dengan kontrol langkah yang sama (maju, mundur, Reset). Gerak kamera tiap peralihan berbeda (naik dan berputar, zoom menembus peta ke warga, orbit, jatuh dari atas, geser panorama) dan tokoh dibuat dari bagian 3D yang rapi. Enam butir rumusan: tugas utama (jam t ke t+24, Beijing), 9 stasiun latih dan 3 stasiun uji, target pengguna, pemanfaatan hasil, risiko utama (contoh data Tiantan), metrik RMSE dan MAE (contoh sederhana) | Tahap 1 |
| 3 | Tahap 2: eksplorasi dan praproses | 2,5 | 5 | 12 × 35.064 = 420.768 baris dengan 18 variabel, 29 fitur dan 1 target, pencegahan kebocoran (aman atau bocor), nilai hilang per kolom beserta penanganannya, hasil praproses (latih dan uji) | Tahap 2 |
| 4 | Tahap 3: skema validasi | 2,5 | 3 | Berurutan lawan acak, lima *fold* (dengan *gap* 24 jam), 9 stasiun latih dan 3 stasiun uji | Tahap 3 |
| 5 | Alur data: dari input sampai output | 1,5 | 7 | Diagram alur lima kolom dari kiri (input) ke kanan (output) yang muncul bertahap dengan panah beranimasi, kolom lain tampil samar sebagai peta jalan. Isi: (1) input: 12 stasiun × 35.064 jam = 420.768 baris, 18 kolom (polutan, cuaca, waktu) dan nilai hilang per kolom; (2) pembagian: 9 stasiun latih dan 3 stasiun uji (Dingling, Wanliu, Shunyi), 80% awal dan 20% akhir, matriks porsi baris 60%, 15%, 5%, 20%; (3) fitur dan praproses: 29 fitur (11, 7, 3, 2, 6), target PM2.5 jam t+24, target kosong dibuang, fitur kosong diisi median data latih, *StandardScaler* per *fold*; (4) validasi dan model: lima *fold* dengan jeda 24 jam (hanya validasi tampil lebih dulu), lalu *naive* (*baseline*), Ridge (model lanjutan final), *random forest* (pembanding), dan kotak eksplorasi pasca tahap 6 yang hanya memakai validasi; (5) output: prediksi PM2.5 24 jam, tabel RMSE atau MAE (sakelar) untuk validasi, 9 stasiun latih, dan 3 stasiun uji, serta diagnosis *learning curve*. Tujuh langkah: lima kolom (validasi dan model dipisah dua langkah) lalu seluruh alur. Klik kolom untuk melompat ke langkahnya | `Laporan/Penjelasan Proyek dan Alur Tahapan.md` Tahap 2 sampai 6; angka validasi dari slide 6 dan 7, angka uji dari slide 8 |
| 6 | Tahap 4: *baseline* | 1,5 | 4 | *Naive forecast*, RMSE 86,82 ± 24,70 per *fold*, RMSE dan MAE (MAE 59,39 ± 16,53), kriteria keberhasilan model lanjutan (menang di setiap *fold*) | Tahap 4 |
| 7 | Tahap 5: model lanjutan | 2,5 | 10 | Definisi Ridge dengan animasi otomatis, definisi *random forest* (ilustrasi 100 pohon dirata-ratakan, angka pohon bukan hasil model), alasan memilih keduanya (dugaan yang diuji), apa itu *tuning*, nilai yang dicoba (Ridge 5 nilai *alpha*, *random forest* 6 kombinasi, total 11 konfigurasi), aturan uji sama dengan *naive* (satu perbedaan diakui), kurva *tuning* Ridge (hampir datar) dan *random forest* (72,91 sampai 75,79), RMSE per *fold* dan rata-rata (86,82 *naive*, 72,83 Ridge, 72,91 *random forest*), total RMSE dan MAE dengan selisih terhadap *naive*, serta pernyataan Ridge dan *random forest* tidak terbedakan | Tahap 5, hasil eksekusi *notebook* bagian 5.1 sampai 5.5 |
| 8 | Tahap 6: evaluasi dan diagnosis | 3 | 6 | Kurva belajar Ridge dan *random forest* (tombol ganti model, kursor di kolom), diagnosis (bukan *overfitting*, kecenderungan *underfitting* atau batas informasi, keyakinan sedang), alur pengujian (pilih model, uji di data baru, bandingkan dengan *naive*), RMSE dan MAE di data uji (tombol RMSE atau MAE; 3 kelompok stasiun), RMSE uji per stasiun (Ridge menang di 12 dari 12). Poin batasan puncak polusi dan Gambar 29 dilepas 1 Des 2026 | Tahap 6, hasil eksekusi *notebook* bagian 6.1 sampai 6.5 |
| 9 | Tahap 7: analisis kesalahan dan etika | 3 | 5 | Pola kesalahan menurut rentang PM2.5 dan musim, kepentingan fitur, RMSE antar stasiun, negatif palsu di atas 250 (1,2% terdeteksi), peran model sebagai alat bantu | Tahap 7, hasil eksekusi *notebook* bagian 7.1 sampai 7.6 |
| 10 | Kesimpulan | 1,5 | 5 | Lima poin teks tanpa visualisasi: tujuan, dataset dan pembagian data, perbandingan dengan *baseline*, model final dan diagnosis, pola kesalahan dan penggunaan | Ringkasan Tahap 1 sampai 7 |

Total 20 menit (0,5 + 1,5 + 2,5 + 2,5 + 1,5 + 1,5 + 2,5 + 3 + 3 + 1,5). Panduan dosen menetapkan presentasi akhir 10 menit dan 5 menit tanya jawab, jadi jatah ini harus dipangkas.

## Hal yang perlu dicek sebelum tampil

* Slide 2 kini 6 langkah (sebelumnya 5), jadi mungkin butuh lebih dari 1,5 menit. Sesuaikan jatah waktu atau pangkas langkah saat latihan.
* Panduan dosen membatasi presentasi akhir hingga 10 slide dan 10 menit. Deck ini 10 halaman (satu slide judul, satu per tahap, satu slide alur input sampai output, satu kesimpulan), jadi jumlahnya memenuhi, tetapi jatah waktu 20 menit tidak. Slide lama yang dibuat untuk progres Pertemuan 13 (maksimal 5 slide) sudah diperluas.
* Desain 9 stasiun latih dan 3 stasiun uji adalah keputusan penulis (16 Nov 2026), sudah dikonfirmasi dosen, dan final.
* Slide ringkasan Tahap 1 sampai 4 sudah diganti slide Tahap 5 atas permintaan penulis (22 Nov 2026). Slide 7 tidak lagi merangkum Tahap 1 sampai 4 dan tidak memuat rencana tahap 6 dan 7. Pengakuan bahwa statistik ringkas periode uji pernah terlihat tidak ada di slide, melainkan di `Laporan/Ringkasan Hasil Per Tahapan.md` (Tahap 3) dan akan ditulis di bab keterbatasan laporan.
* Slide 7 kini berisi 10 langkah (sebelumnya 7, sebelum *random forest* ditambahkan) dalam jatah 2,5 menit, jadi mungkin perlu dipangkas saat latihan. PDF presentasi dihapus dari repositori (25 Nov 2026) dan akan dibuat ulang setelah isi slide final.
* Slide 7 menyajikan alasan memilih Ridge dan *random forest* sebagai dugaan yang diuji, bukan hasil terbukti, dan menyatakan keduanya tidak terbedakan. Keputusan akhir (Ridge final, *random forest* pembanding) ada di slide 8 dan protokol yang disetujui penulis (29 Nov 2026).
* Slide 8 (29 dan 30 Nov 2026) menampilkan hasil data uji. Angkanya hanya dari `Hasil/Tabel` (`t6_*`, `t7_*`, `log_pembukaan_data_uji.csv`) lewat `Skrip/bangun_data_slide8.py`, yang tidak membuka `fitur_uji.csv`. Data uji dibuka satu kali (lihat log). Bila angka tabel berubah, jalankan ulang skrip itu supaya blok data di `SLIDE7.html` ikut berubah.
* Slide 8 tidak memuat sitasi pustaka. Aturan diagnosis kurva belajar (penurunan 50% ke 100% dibandingkan sd selisih berpasangan, selisih latih dan validasi di atas 20%) adalah usulan penulis yang ditulis sebelum dijalankan, bukan aturan dosen.
* Durasi 3 menit untuk 6 langkah slide 8 adalah perkiraan, belum dicoba berbicara. Pangkas langkah 2 atau 5 bila kelebihan waktu.
* Nama folder `Presentasi Tahap 1-4` tidak diubah supaya tautan lama tetap berlaku, walaupun isinya sampai Tahap 7 dan kesimpulan.
* Nama dosen tidak dicantumkan karena belum tertulis di sumber.
* Slide 5 (alur input sampai output, 6 Des 2026) menambah satu slide: urutan lama slide 5 sampai 9 kini slide 6 sampai 10, jadi jatah waktu naik 1,5 menit dan lebih jauh dari 10 menit. Slide ini tidak punya data sendiri. Angkanya diketik dari tabel yang sudah dipakai slide lain (validasi: `t4_tabel_baseline.csv`, `t5_tabel_rf_vs_ridge.csv`; uji: `t7_tabel_hasil_uji_kelompok.csv`, sama dengan slide 8) dan dari notebook (`Notebook/Peramalan PM2.5 Beijing 24 Jam ke Depan.ipynb`: `SimpleImputer(median)`, `StandardScaler`, `TimeSeriesSplit(n_splits=5, gap=24)`). Angka uji muncul di slide ini dan di slide 8, keduanya hasil satu pembukaan data uji (29 Nov 2026).
* Kotak eksplorasi pasca tahap 6 di slide 5 hanya meringkas bahwa percobaan tambahan (fitur, *gradient boosting*, jaringan saraf, model dan *ensemble*) dijalankan di validasi dan tidak mengubah model final. Rinciannya ada di `Laporan/Percobaan Mengatasi Underfitting.md` dan `Hasil/Tabel/x*`. TabPFN tidak termasuk model yang dijalankan.
* Nomor gambar slide 5 ditulis Gambar 13A supaya nomor Gambar 14 sampai 34 di slide lain tidak berubah.

## Peragaan input, output, dan RMSE

`Presentasi/Demo Input Output dan RMSE.html` adalah satu berkas mandiri (HTML, CSS, JS) untuk menjelaskan alur data masuk, perhitungan Ridge final, dan perhitungan RMSE langkah demi langkah. Bobot Ridge dilatih ulang dari berkas latih dengan konfigurasi *notebook* dan dicocokkan dengan RMSE validasi 5 lipatan (72,8337). Jendela RMSE memakai keluaran uji yang sudah dilaporkan (`t7_prediksi_uji.csv`), hanya untuk peragaan.
