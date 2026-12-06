# Gambar

Sembilan belas grafik dari *notebook* (`Notebook/Peramalan PM2.5 Beijing 24 Jam ke Depan.ipynb`). Awalan `t2_` sampai `t7_` menandai tahap, nomor mengikuti urutan kerja sebelumnya, bukan tahap pada presentasi (misalnya `t7_01` memuat evaluasi final yang kini ada di Tahap 6, bagian 6.4). Gambar dibuat dari eksekusi *notebook* 9/3 pada 16 Nov 2026 dan ditimpa setiap *notebook* dijalankan.

**Data uji tidak divisualisasikan nilainya.** Grafik yang menyebut data uji (`t2_02`, `t3_01`) hanya memakai waktu dan jumlah baris. Nilai PM2.5 data uji dibuka satu kali di akhir proyek.

| Berkas | Langkah | Isi |
|---|---|---|
| `t2_02_pembagian_data.png` | Sisihkan data uji | Pembagian latih, uji, dan stasiun uji, luas sebanding jumlah baris |
| `t2_03_jarak_stasiun_uji.png` | Pilih stasiun uji | Jarak Wasserstein PM2.5 tiap stasiun, tiga stasiun uji diberi warna |
| `t2_04_sebaran_pm25.png` | EDA data latih | Sebaran PM2.5 per jam dengan median dan rata-rata |
| `t2_05_nilai_hilang_per_kolom.png` | Praproses nilai hilang | Persen jam kosong per kolom |
| `t2_06_lama_nilai_hilang.png` | Praproses nilai hilang | Lama data PM2.5 kosong berturut-turut |
| `t2_07_alur_praproses.png` | Tahap 2 | Diagram alur praproses: sisihkan data uji, EDA, fitur dan target, buang baris yang targetnya masuk periode uji, nilai hilang, tabel latih |
| `t2_08_contoh_satu_baris.png` | Tahap 2 | Diagram contoh satu baris: fitur pada jam t dan target pada jam t+24 |
| `t3_01_fold_validasi.png` | Skema validasi | Lima *fold* `TimeSeriesSplit` dan posisi data uji |
| `t4_01_baseline_rmse_per_fold.png` | *Baseline* | RMSE *naive forecast* di tiap *fold* |
| `t5_01_ridge_per_fold.png` | Model lanjutan | RMSE tiap *fold* untuk *naive* dan Ridge |
| `t5_04_tuning_rf.png` | *Tuning random forest* | Rata-rata RMSE validasi silang RF terhadap `min_samples_leaf` (skala log) untuk dua nilai `max_features`, dengan garis *naive* dan Ridge |
| `t5_05_ridge_vs_rf_per_fold.png` | Pembanding | RMSE tiap *fold* untuk *naive*, Ridge, dan RF |
| `t5_03_tuning_ridge.png` | *Tuning* Ridge | Rata-rata RMSE validasi silang Ridge terhadap `alpha` (skala log), dengan garis *naive* |
| `t6_02_learning_curve.png` | Diagnosis | *Learning curve* RMSE latih dan validasi untuk Ridge dan RF (rata-rata ± sd antar *fold*), dengan garis *naive* |
| `t7_02_residual.png` | Analisis kesalahan | Aktual dan residual terhadap prediksi Ridge pada data uji (hexbin dan rata-rata per kelompok prediksi) |
| `t7_01_rmse_uji_per_stasiun.png` | Evaluasi final | RMSE data uji per stasiun untuk *naive*, Ridge, dan RF |
| `t6_03_hasil_uji_kelompok.png` | Evaluasi final (6.3) | RMSE dan MAE data uji per kelompok (9 stasiun latih, 3 stasiun uji, semua) untuk *naive*, Ridge final, dan RF pembanding. Dibuat 1 Des 2026 dari tabel yang sudah ada |
| `t7_03_rmse_menurut_rentang.png` | Analisis kesalahan (7.2) | RMSE Ridge dan *naive* menurut rentang PM2.5 aktual pada data uji |
| `t7_04_kepentingan_fitur.png` | Kepentingan fitur (7.1) | Kenaikan RMSE uji bila satu kelompok fitur diacak, 10 pengulangan |
| `x1_01_lag_rolling_per_fold.png` | Eksplorasi pasca-tahap 6 (X1.3) | RMSE validasi per *fold* untuk empat himpunan fitur (F1 sampai semua fitur *lag* dan *rolling*) pada Ridge dan RF. Data uji tidak dibuka |
| `x1_02_learning_curve_lag_rolling.png` | Eksplorasi pasca-tahap 6 (X1.4) | *Learning curve* Ridge dan RF untuk F1 (S0) dibanding fitur *lag* dan *rolling* tambahan (S1, S3): RMSE latih (putus-putus) dan validasi, rata-rata 5 *fold*. Data uji tidak dibuka |
| `x2_01_siklik_kalender_per_fold.png` | Eksplorasi 2 pasca-tahap 6 (X2.3) | RMSE validasi per *fold* untuk empat himpunan fitur (F1, F1 + siklik tambahan, F1 + kalender, semuanya) pada Ridge dan RF. Data uji tidak dibuka |
| `x2_02_learning_curve_siklik_kalender.png` | Eksplorasi 2 pasca-tahap 6 (X2.4) | *Learning curve* Ridge dan RF untuk F1 (S0) dibanding K1, K2, K3 (siklik tambahan dan kalender): RMSE latih (putus-putus) dan validasi, rata-rata 5 *fold*. Data uji tidak dibuka |
| `xd_01_temp_dewp_per_fold.png` | Eksplorasi 3 pasca-tahap 6 (XD.3) | RMSE validasi per *fold* untuk F1 (T0) dan F1 + TEMP dikurangi DEWP (T1) pada Ridge dan RF. Data uji tidak dibuka |
| `xd_02_learning_curve_temp_dewp.png` | Eksplorasi 3 pasca-tahap 6 (XD.4) | *Learning curve* Ridge dan RF untuk F1 (T0) dibanding F1 + TEMP dikurangi DEWP (T1): RMSE latih (putus-putus) dan validasi, rata-rata 5 *fold*. Data uji tidak dibuka |
| `x_musim_01_rmse_per_fold.png` | Eksplorasi interaksi musim (XM.4) | RMSE validasi per *fold* untuk S0, M1 sampai M4, dan model terpisah per musim (P) pada Ridge dan RF. Data uji tidak dibuka |
| `x_musim_02_learning_curve.png` | Eksplorasi interaksi musim (XM.5) | *Learning curve* Ridge dan RF untuk F1 (S0) dibanding M2, M3, M4 (interaksi musim): RMSE latih (putus-putus) dan validasi, rata-rata 5 *fold*. Data uji tidak dibuka |
| `xn_01_tetangga_per_fold.png`, `xn_02_learning_curve_tetangga.png` | Eksplorasi fitur stasiun tetangga (XN.3 dan XN.4) | RMSE validasi per *fold* untuk S0, N1, N2, N3, dan *learning curve* Ridge dan RF (RMSE latih putus-putus dan validasi, rata-rata 5 *fold*). Hanya 9 stasiun latih, data uji dan stasiun uji tidak dibuka |
| `gb_01_learning_curve_lgbm_vs_ridge_rf.png`, `gb_02_kurva_iterasi.png` | Eksplorasi *gradient boosting* tertala (Percobaan 6A) | *Learning curve* Ridge, RF, dan LightGBM terpilih (RMSE latih dan validasi, rata-rata ± sd antar *fold*), dan kurva RMSE latih dan validasi luar menurut jumlah pohon untuk konfigurasi terpilih dan konfigurasi kontras kapasitas tinggi (deskriptif). Hanya validasi, data uji tidak dibuka |
| `x6d_01_rmse_per_horizon.png`, `x6d_02_learning_curve_per_horizon.png`, `x6d_03_batas_atas_cuaca.png`, `x6d_04_taksiran_lantai.png` | Percobaan 6D, `Eksplorasi Diagnosis Horizon.ipynb` | RMSE dan rasio terhadap *naive* menurut horizon, *learning curve* Ridge dan RF per horizon, batas atas dengan cuaca aktual jam target (bocor secara desain, bukan model) dan *learning curve* h=24 dengan dan tanpa cuaca, serta taksiran variasi lokal dari PM2.5 stasiun lain pada jam target (bocor secara desain). Hanya validasi, data uji dan stasiun uji tidak dibuka |
| `x6e_01_rmse_model_ensemble.png`, `x6e_02_learning_curve_model_ensemble.png` | Percobaan 6E, `Eksplorasi Model dan Ensemble.ipynb` | RMSE validasi dan latih 15 model tunggal dan 5 gabungan (sumbu dimulai dari 40), dan *learning curve* Ridge, RF, MLP `alpha=30`, rata-rata Ridge+RF, dan rata-rata Ridge+RF+MLP |
| `x6c_01_selisih_rmse_per_teknik.png`, `x6c_02_learning_curve_bobot_dan_stasiun.png` | Percobaan 6C, `Eksplorasi Target dan Bobot.ipynb` | Penurunan RMSE validasi tiap teknik (target, bobot sampel, loss, cakupan, *winsorizing*) terhadap S0 pada Ridge dan RF, dan *learning curve* S0, bobot c3, dan kombinasi pasca-hoc k1. Hanya validasi, data uji tidak dibuka |
| `x6b_01_peta_latih_valid.png`, `x6b_02_kurva_epoch.png`, `x6b_03_learning_curve_nn.png`, `x6b_04_selisih_per_fold.png` | Percobaan 6B, `Eksplorasi Jaringan Saraf.ipynb` | Peta RMSE latih terhadap validasi semua konfigurasi jaringan saraf, kurva per epoch (lebar 4, 64, (256,256), dan MLP horizon bantu), *learning curve* Ridge, RF, MLP, dan MLP horizon bantu, dan selisih per fold terhadap Ridge |
| `docx_01_pembagian_data.png`, `docx_02_fold_validasi.png`, `docx_03_learning_curve.png`, `docx_04_rmse_menurut_rentang.png` | Gambar 1 sampai 4 pada `Laporan/Laporan Akhir.docx` | Gambar ulang khusus untuk lebar satu kolom templat IEEE (3,38 inci, huruf sekitar 7 pt), dari `docx_gambar.py`. Isi dan angka sama dengan `t2_02`, `t3_01`, `t6_02`, dan `t7_03`, hanya tata letak yang dipadatkan dan judul di dalam gambar dihapus karena sudah ada pada keterangan gambar. Gambar asli tidak diganti dan tetap dipakai *notebook* dan `Laporan Akhir.md`. Nilai uji tidak dibuka lagi: `docx_04` memakai angka dari keluaran sel *notebook* |
