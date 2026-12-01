# DESIGN.md: Panduan Gaya dan Asal Angka Presentasi Tahap 1 sampai 6

Gaya mengikuti presentasi Tugas Besar Algoritma Komputasi (repo `LippyyDev/Tugas-Besar-Algoritma-Komputasi`, folder `PRESENTASI`): tema gelap bergaya Palantir, garis tipis, label mono kapital, satu warna aksen biru, satu warna pendamping kuning. Bila dokumen ini berbeda dengan kode, kode yang benar.

## 1. Prinsip

* Layar bukan tempat membaca. Teks sedikit, gambar yang menjelaskan, dan setiap gambar bisa disentuh (geser, klik, atau arahkan kursor).
* Satu langkah satu ide. Langkah bisa diulang dengan tombol Reset atau tombol `R`.
* Warna selalu bermakna (bagian 3).
* Semua angka berasal dari eksekusi kode (bagian 5). Angka yang hanya contoh diberi label **CONTOH HIPOTETIS** di gambar.
* Dugaan diberi kata "dugaan". Keputusan yang belum disetujui dosen diberi tanda [Usulan].
* Aturan tulis: Bahasa Indonesia, istilah asing miring, tanpa tanda pisah panjang, tanpa tanda hubung sebagai pemisah kalimat.

## 2. Struktur berkas

| Berkas | Fungsi |
|---|---|
| `SLIDE1.html` sampai `SLIDE8.html` | Satu slide satu berkas (HTML, CSS, JS sendiri) |
| `INDEX.html` | Daftar slide dengan pratinjau; daftar `SLIDES` berisi judul, menit, berkas |
| `ASET/` | `LOGO-UNHAS.png`, `tema.css`, `tema.js` (tema terang atau gelap dan transisi tirai). Tiga gambar meme sampul dihapus 1 Des 2026 |
| `Skrip/bangun_geo_slide1.py` | Mengunduh paket npm echarts 4.9.0, mendekode batas provinsi Tiongkok dan 16 distrik Beijing, menyederhanakannya, dan menanamnya di `SLIDE1.html` (`/*GEO*/…/*GEOEND*/`); juga memuat 12 posisi stasiun perkiraan dan memeriksa tiap stasiun jatuh di distrik yang benar |
| `Skrip/geo_slide1.json` | Keluaran skrip di atas |
| `Skrip/bangun_data_slide.py` | Menghitung data yang ditampilkan di slide 1 sampai 6, hanya dari data latih |
| `Skrip/bangun_data_slide7.py` | Menyusun data slide 7 dari tabel hasil di `Hasil/Tabel` (tidak membuka `fitur_uji.csv`), menulis `data_slide7.json`, dan mengganti blok `/*D7*/…/*D7END*/` di `SLIDE7.html` |
| `Skrip/data_slide7.json` | Keluaran skrip di atas |
| `Skrip/bangun_data_slide8.py` | Menyusun data slide 8 dari tabel `t7_*` di `Hasil/Tabel` dan `t7_prediksi_uji.csv` (tidak membuka `fitur_uji.csv`), menulis `data_slide8.json`, dan mengganti blok `/*D8*/…/*D8END*/` di `SLIDE8.html` |
| `Skrip/data_slide8.json` | Keluaran skrip di atas |
| `Skrip/data_slide.json` | Keluaran skrip di atas (kurva contoh, sebaran, per bulan, per jam, porsi galat) |
| `vercel.json` | Alamat pendek `/slide1` sampai `/slide8` bila di-*deploy* |

## 3. Token dan makna warna

| Token | Nilai | Makna di slide ini |
|---|---|---|
| `--bg` | `#050507` | latar |
| `--panel` | `#0a0b0f` | permukaan kartu dan dock |
| `--text` / `--body` / `--mute` | `#f1f2f6` / `#c4c7d4` / `#80849a` | teks utama / isi / label |
| `--accent` | `#7db4ff` | biru: data latih, prediksi *naive*, tahap yang sudah dikerjakan, aturan yang aman |
| `--accent-bright` | `#c4dcff` | biru terang: sorotan dan judul miring |
| `--amber` | `#ffc266` | kuning: data uji dan peringatan, kenyataan, galat (meleset), validasi musim dingin, kebocoran, hal yang butuh keputusan |
| abu | `#80849a` | tidak dipakai, belum dikerjakan, netral |

Huruf: Space Grotesk (isi dan judul) dan JetBrains Mono (label, angka, penanda). Tema terang dibuat dengan `filter: invert(1) hue-rotate(180deg)` pada `html`, jadi warna di dalam SVG tidak perlu dibuat dua versi.

## 4. Tata letak dan pola slide

Panggung 1920 × 1080. Kolom kiri berisi blok teks bertahap (yang aktif terang, dua sebelumnya redup, yang lebih lama disembunyikan). Kolom kanan berisi satu panel dengan judul gambar (`Gambar N`), angka bacaan di kanan atas, area gambar SVG 942 × 526, dan keterangan satu sampai dua baris di bawah. Langkah ditulis sebagai fungsi yang tidak bergantung urutan, supaya `?step=N` dan tombol mundur selalu menghasilkan tampilan yang sama.

## 5. Langkah per slide dan asal angka

| Slide | Langkah (Gambar) | Interaksi | Asal angka |
|---|---|---|---|
| 1 | Satu adegan otomatis ±10 detik (tanpa nomor gambar): peta 3D kanvas dengan proyeksi perspektif buatan sendiri. Fase 0 sampai 3,8 s Tiongkok (provinsi naik bergelombang dari Beijing, mercusuar dan riak di Beijing); 3,8 sampai 7,2 s zoom ke Beijing dengan kurung bidik; 7,2 sampai 10,4 s 16 distrik dan 12 tiang stasiun naik berurutan (9 biru latih, 3 kuning uji: Dingling, Wanliu, Shunyi); sesudahnya partikel data mengalir ke cincin pusat berlabel t + 24 jam dan kamera mengorbit pelan | tombol R memutar ulang; `?t=detik` membekukan pada detik tertentu | Batas wilayah dari paket npm echarts 4.9.0 (`Skrip/bangun_geo_slide1.py`), hanya ilustrasi. Posisi 12 stasiun perkiraan penulis (dataset tanpa koordinat), diperiksa jatuh di distrik yang benar dan diberi keterangan di slide. 35.064 jam per stasiun = 420.768 baris dibagi 12. Tinggi tiang, partikel, dan riak adalah hiasan gerak, bukan data |
| 2 | 01 deret waktu PM2.5, studi kasus dan jam t ke t+24 (tiga langkah); 02 rumusan satu kalimat; 03 RMSE dan MAE pada contoh hipotetis; 04 siapa yang menentukan RMSE; 05 tiga tantangan | seret jam t, seret ujung batang galat, tombol skenario (Awal, Stabil, Meleset ekstrem) | Kurva contoh: `data_slide.json` (Tiantan, 336 jam dari 2013-11-11, data latih). Porsi 5% galat terbesar di Gambar 4: `porsi_galat` di berkas yang sama. Contoh di Gambar 3 hanya hitungan hipotetis (galat 10, 10, 10, dan satu galat yang bisa diseret; awal 100 memberi MAE 32,5 dan RMSE 50,7; skenario Stabil 25 ×4 memberi MAE 25,0 dan RMSE 25,0, skenario Meleset ekstrem 0, 0, 0, 100 memberi MAE 25,0 dan RMSE 50,0). Kartu MAE dan RMSE di Gambar 3 menampilkan rumus yang terisi angka batang dan ikut berubah saat diseret. Persegi di Gambar 3 berukuran sisi = 0,72 × galat (skala sendiri, terpisah dari skala batang), sehingga luasnya sebanding dengan galat kuadrat; arsiran kuning adalah selisih RMSE dan MAE |
| 3 | 06 struktur dataset; 07 fitur dan target; 08 pencegahan kebocoran; 09 nilai hilang; 10 hasil praproses | tidak ada seret atau sorot; kartu aman dan bocor pada gambar 08 bergantian otomatis dan bisa diklik | 420.768 baris, 29 fitur (11, 7, 3, 2, 6), 246.798 latih dan 82.151 uji dari notebook dan `data_slide.json`; persentase kosong per kolom dari `Hasil/Tabel/t2_tabel_nilai_hilang.csv`; kurva gambar 08 dari 14 hari PM2.5 Tiantan (data latih) |
| 4 | 11 urut atau acak; 12 lima *fold* (lama latih dan validasi tertulis di tiap batang); 13 stasiun latih dan stasiun uji | sakelar, klik *fold*, kursor di matriks stasiun | Tanggal *fold* di-*assert* terhadap notebook; batas uji 2016-05-12 19:00 (jam ke 28.051) |
| 5 | 14 *naive forecast*; 15 RMSE tiap *fold*; 16 RMSE dan MAE; 17 kriteria keberhasilan model lanjutan | seret jam t, kursor di batang, seret garis model contoh (Gambar 17) | RMSE *naive* 86,82 ± 24,70 (*fold* 101,7 / 62,2 / 103,6 / 57,7 / 108,8), MAE 59,39 ± 16,53 dari notebook; 5% galat terbesar menyumbang 48,7% jumlah kuadrat galat dan 22,1% galat mutlak, dihitung di `Skrip/bangun_data_slide.py` pada seluruh data latih (bukan per *fold*). Garis model di Gambar 17 adalah contoh hipotetis (satu nilai RMSE di semua *fold*), dibandingkan dengan RMSE *naive* tiap *fold* |
| 6 | 18 pemilihan model lanjutan (animasi enam tahap (satu siklus sekitar 18 detik) pada satu studi kasus: jam nyata dan fiturnya; Ridge sebagai garis lurus pada 15 titik nyata; balok bobot 5 fitur riwayat mengecil saat *alpha* naik dari 0 ke 1000 (koefisien nyata, garis putus = bobot tanpa penalti); Ridge 29 fitur sebagai penjumlahan dari rata-rata 81,2 ke 121,5; tiga pohon *random forest* bertanya lalu 100 pohon dirata-ratakan jadi 132,6, hasil dibanding kenyataan 206); 19 mengapa dua model dibandingkan (animasi linear lawan nonlinear pada satu fitur, titik embun: awan 700 titik jam nyata data latih, rata-rata per kelompok, garis lurus lalu garis bertangga pohon; teks dipangkas: dua label legenda, satu kalimat "polanya ada, tetapi titik tersebar lebar", dan catatan ilustrasi; angka RMSE tidak ditampilkan di gambar; data dari `Skrip/bangun_data_slide6.py`); 20 pengaturan hiperparameter (animasi: 11 konfigurasi diuji di 5 *fold*, lalu RMSE dan yang terpilih); 21 hasil *tuning* Ridge dan *random forest* dalam satu gambar (animasi bertahap: lima titik Ridge hampir sejajar, enam titik *random forest* dalam dua garis menurut *max_features*, garis *naive* 86,82, lalu konfigurasi terbaik bertanda kuning di tepi batas pencarian); 22 RMSE tiap *fold* dan rata-rata; 23 total RMSE, MAE, dan selisih (teks poin 06 dipersingkat atas permintaan penulis) | kursor di titik kurva, di *fold*, dan di batang selisih | Semua angka dari eksekusi *notebook* bagian 05: `Hasil/Tabel/t5_tabel_ridge.csv`, `t5_tabel_ridge_per_fold.csv`, `t5_tabel_tuning_ridge.csv`, `t5_tabel_tuning_rf.csv`, `t5_tabel_rf_vs_ridge.csv`, `t5_tabel_rf_vs_ridge_per_fold.csv`. *Naive* 86,82 ± 24,70 dari slide 5. Ridge `alpha=1000` 72,83 ± 19,38 dan *random forest* (`min_samples_leaf=200`, `max_features=0,33`) 72,91 ± 19,40. Penurunan terhadap *naive*: RMSE 13,99 (16,1%) dan MAE 4,88 (8,2%) untuk Ridge; RMSE 13,91 (16,0%) dan MAE 5,01 (8,4%) untuk *random forest* (dua angka *random forest* dihitung dari angka yang tampil, bukan dari CSV). Gambar 18 memakai koefisien Ridge (semua data latih, tanpa penalti sampai *alpha* 1000, 5 fitur lag 1, lag 2, lag 3, lag 6, rata 6 jam) dan tebakan 5 dari 100 pohon *random forest* (konfigurasi terpilih, `random_state=42`) untuk satu baris data latih (Wanshouxigong, 17 Des 2014 19.00, posisi baris 234830 setelah baris tanpa target dibuang). Sumbangan Ridge = bobot x nilai fitur terbaku, dihitung dari model Ridge *alpha* 1000 pada seluruh data latih. Jalur pertanyaan pohon diambil dari tiga pohon pertama dengan ambang dikembalikan ke satuan asli. Baris ini ikut melatih model, jadi gambar ini hanya menunjukkan cara kerja, bukan akurasi (kenyataan 206 µg/m³ ditampilkan sebagai konteks). Gambar 18 dan 19 dihitung oleh `Skrip/bangun_data_slide6.py` dari `Data/Data Olahan/fitur_latih.csv` saja (data uji tidak dibuka) dan disimpan di `Skrip/data_slide6.json` (termasuk sampel acak 350 baris dengan seed 7 untuk sebaran): deskriptif pada data latih, bukan skor validasi. Gambar 19 hanya memakai satu fitur (titik embun), tanpa angka RMSE karena selisihnya kecil (dalam sampel 80,44 untuk garis linear dan 79,00 untuk pohon, simpangan baku target 80,44), jadi hanya bentuk pola yang ditunjukkan. Gambar 20 dan 21 dari `t5_tabel_tuning_ridge.csv` dan `t5_tabel_tuning_rf.csv`. Sumbu RMSE Gambar 21 dimulai dari 70 (bukan nol) dan diberi catatan di judul gambar |
| 7 | 24 kurva belajar (satu langkah: kurva dulu, anotasi diagnosis muncul sesudah sekitar 3 detik); 25 alur pengujian; 26 RMSE dan MAE di data uji; 27 RMSE *naive*, Ridge, dan *random forest* per stasiun pada skala sama 40 sampai 100 (titik Ridge dan RF nyaris berimpit; sebelumnya diagram selisih, diganti karena skala yang diperbesar menyesatkan); 28 RMSE uji per stasiun; Gambar 29 (batasan puncak polusi) dan poin 06 dilepas dari alur slide 7 atas permintaan penulis 1 Des 2026, kodenya masih ada di berkas tetapi tidak ditampilkan | tombol Ridge atau *random forest* dan tombol pola pembanding (Gambar 24), kursor di kolom kurva, kursor di kartu (25), tombol RMSE atau MAE (26), kursor di baris stasiun (27 dan 28), kursor di titik K0 sampai K4 (29) | `Hasil/Tabel/t6_tabel_learning_curve.csv` dan `t6_tabel_learning_curve_per_fold.csv` (kurva; penurunan 50% ke 100% dan sd selisih berpasangan dihitung di skrip dari tabel per *fold*), `t7_tabel_hasil_uji_kelompok.csv` (RMSE dan MAE tiga kelompok; perbaikan RMSE dari kolom tabel, perbaikan MAE pada tombol MAE dihitung di halaman dari dua angka yang tampil), `t7_tabel_hasil_uji_stasiun.csv` (perbaikan per stasiun dihitung di skrip; RMSE *random forest* per stasiun ikut dimuat), `t7_tabel_hasil_uji_sd_stasiun.csv` (sd 7,16 antar stasiun), `t6_tabel_percobaan_underestimasi.csv` (K0 sampai K4, validasi), `t7_prediksi_uji.csv` (3.660 jam nyata di atas 250, 114 diprediksi Ridge di atas 250, rata-rata 349 dan 147), `log_pembukaan_data_uji.csv` (satu baris, *commit* `f3b811f`). Garis putus di Gambar 24 (setelah anotasi diagnosis muncul) adalah pola contoh *underfitting*, seimbang, dan *overfitting* yang dibuat tangan sebagai ilustrasi (keterangan hipotetis ada di baris keterangan bawah gambar), bukan hasil model |
| 8 | 30 pola kesalahan (RMSE Ridge per rentang PM2.5 aktual, rata-rata prediksi 147 lawan aktual 349 di atas 250, porsi 10% galat terbesar, RMSE per musim); 31 kepentingan fitur (kenaikan RMSE bila kelompok diacak, label tafsir domain ditandai penilaian penulis); 32 RMSE per stasiun dengan rata-rata PM2.5 dan perbaikan terhadap *naive*; 33 dua kisi 10 kali 10 (jam di atas 250 yang terdeteksi: Ridge 1 titik, *naive* 36 titik, dibulatkan dari 1,2% dan 36,3%); 34 alur model, ahli dan otoritas, keputusan (poin fitur sensitif dan proksi beserta gambarnya dihapus atas permintaan penulis 1 Des 2026) | satu poin per langkah (lima langkah), kursor di batang (30, 31, 32), alur 34 muncul bertahap | `Hasil/Tabel/t7_tabel_galat_rentang.csv`, `t7_tabel_galat_musim.csv`, `t7_tabel_galat_tinggi.csv`, `t7_tabel_profil_salah_besar.csv`, `t7_tabel_kepentingan_fitur.csv`, `t7_tabel_per_stasiun.csv` (RMSE 58,6 sampai 80,5, korelasi dengan rata-rata PM2.5 0,98, perbaikan 16,5% sampai 19,9%, *recall* di atas 150 8,7% sampai 29,4%), `t7_prediksi_uji.csv`. Pengelompokan perkotaan dan pinggiran, tafsir domain fitur, dan alur pemakaian (Gambar 34) adalah penilaian atau usulan penulis, bukan hasil uji. Jam transisi cuaca mendadak tidak dianalisis dan sengaja tidak ditulis sebagai temuan |

## 6. Batas kejujuran isi

* Slide 1 sampai 6 tidak memakai data uji. Skrip data hanya membaca baris sebelum 2016-05-12 19:00 dan men-*assert* batas itu.
* Slide 7 menampilkan hasil data uji yang dibuka satu kali pada 29 Nov 2026 (`log_pembukaan_data_uji.csv`). Skripnya meng-*assert* log berisi satu baris dan hanya membaca tabel hasil, bukan data fitur uji. Hasil uji tidak dipakai menyetel ulang apa pun.
* Musim tiap *fold* diturunkan dari tanggal validasi. Penjelasan bahwa simpangan baku besar karena beda musim adalah dugaan.
* Statistik ringkas periode uji pernah terlihat (7 dan 15 Nov 2026) dan tidak dipakai. Hal ini diakui di slide 4 dan 6.
* Aturan *gap* sama dengan horizon belum punya sumber *peer review* yang terbaca. Slide 4 dan 6 menyebutnya.
* Tidak ada sitasi pustaka di slide. Bila nanti ditambahkan, ikuti Aturan Sitasi proyek dan verifikasi dulu.

## 7. Daftar periksa per slide

1. Tidak ada galat JavaScript di konsol.
2. Tidak ada elemen di bawah y = 1000 atau di kanan x = 1830 pada panggung 1920 × 1080.
3. Tiap langkah dicek dengan `?step=N` dalam tema gelap dan terang.
4. Maju di langkah terakhir dan mundur di langkah pertama berpindah slide dengan benar.
5. Angka di slide dicocokkan dengan keluaran notebook atau skrip, bukan diketik dari ingatan.
