# Tabel

Tabel CSV keluaran *notebook* (Tahap 2 sampai 7). Tabel yang ditandai "tidak lagi dibuat *notebook*" berasal dari versi sebelum 1 Des 2026 dan disimpan sebagai arsip.

| Berkas | Isi |
|---|---|
| `t2_tabel_nilai_hilang.csv` | Persen nilai hilang per kolom (9 stasiun latih, data latih) |
| `t2_tabel_ringkas_stasiun.csv` | Rata-rata, median, dan persen hilang PM2.5 per stasiun (12 stasiun, sebelum batas uji), dengan kolom `kelompok` (latih atau uji). Dibuat versi *notebook* sebelum 1 Des 2026, tidak lagi dibuat *notebook* |
| `t2_tabel_distribusi_stasiun.csv` | Jarak distribusi PM2.5 tiap stasiun terhadap 11 stasiun lain (Wasserstein dan KS, sebelum batas uji), dasar memilih tiga stasiun uji |
| `t2_tabel_ffill.csv` | RMSE Ridge (rata-rata dan simpangan baku antar *fold*) untuk batas *forward fill* 0 sampai 24 jam (9 stasiun latih, data latih) |
| `t4_tabel_baseline.csv` | RMSE dan MAE (rata-rata dan sd antar *fold*) *naive forecast* |
| `t5_tabel_ridge.csv` | RMSE dan MAE (rata-rata dan sd antar *fold*) *naive* dan Ridge, perbaikan terhadap *naive* (bagian 5.2) |
| `t5_tabel_ridge_per_fold.csv` | RMSE tiap *fold* untuk *naive* dan Ridge (bagian 5.2) |
| `t5_tabel_tuning_ridge.csv` | Ringkasan 5 nilai `alpha` *tuning* Ridge (bagian 5.1): RMSE dan MAE rata-rata dan sd, selisih berpasangan terhadap `alpha=1` |
| `t5_tabel_tuning_ridge_per_fold.csv` | RMSE dan MAE tiap *fold* untuk 5 nilai `alpha` Ridge |
| `t5_tabel_tuning_rf.csv` | Ringkasan 6 konfigurasi *tuning random forest* (bagian 5.3): RMSE dan MAE rata-rata dan sd |
| `t5_tabel_tuning_rf_per_fold.csv` | RMSE dan MAE tiap *fold* untuk 6 konfigurasi RF |
| `t5_tabel_rf_vs_ridge.csv` | *Naive*, Ridge, dan RF terpilih: RMSE dan MAE rata-rata dan sd, perbaikan terhadap *naive* (bagian 5.4) |
| `t5_tabel_rf_vs_ridge_per_fold.csv` | RMSE tiap *fold* untuk *naive*, Ridge, RF, dan selisih RF dikurangi Ridge (bagian 5.4) |
| `t5_tabel_rf_seed.csv` | RMSE RF terpilih dengan 4 *seed* (dibuat versi *notebook* sebelum 1 Des 2026, tidak lagi dibuat *notebook*) |
| `t5_tabel_galat_rentang.csv` | Bias dan RMSE *naive*, Ridge, RF menurut rentang PM2.5 sebenarnya, data validasi (dibuat versi *notebook* sebelum 1 Des 2026, tidak lagi dibuat *notebook*) |
| `t5_tabel_semua_eksperimen.csv` | 7 konfigurasi Ridge (nilai `alpha` dan fitur) dan *naive forecast* dengan RMSE, MAE, sd, perbaikan terhadap *naive*, dan RMSE tiap *fold*. Konfigurasi *random forest* ada di `t5_tabel_tuning_rf.csv`. Tabel gabungan 13 konfigurasi dan *naive* ada di `Laporan/Tabel Hasil Percobaan Tahap 5.md` |
| `t6_tabel_percobaan_underestimasi.csv` | Lima model (Ridge acuan dan empat kandidat) pada validasi 5 *fold*: RMSE, MAE, selisih terhadap Ridge, RMSE dan bias di atas 250, *recall* dan alarm palsu di atas 150 (dibuat versi *notebook* sebelum 1 Des 2026, tidak lagi dibuat *notebook*) |
| `t6_tabel_percobaan_per_fold.csv` | RMSE tiap *fold* untuk kelima model (dibuat versi *notebook* sebelum 1 Des 2026, tidak lagi dibuat *notebook*) |
| `t6_tabel_kalibrasi.csv` | Rata-rata prediksi dan rata-rata sebenarnya menurut rentang prediksi, untuk kelima model (dibuat versi *notebook* sebelum 1 Des 2026, tidak lagi dibuat *notebook*) |
| `t6_tabel_learning_curve.csv` | RMSE dan MAE latih dan validasi (rata-rata dan sd antar *fold*) untuk Ridge dan RF pada 10, 25, 50, 75, 100 persen data latih terbaru (bagian 6.1) |
| `t6_tabel_learning_curve_per_fold.csv` | Hasil per *fold* dan per ukuran untuk *learning curve* (jam dan baris latih, RMSE, MAE) |
| `log_pembukaan_data_uji.csv` | Log pembukaan data uji (waktu, *hash* berkas, *hash* konfigurasi, *hash commit*). Dua baris: evaluasi final 29 Nov 2026 dan pengecualian Tahap 7 30 Nov 2026 |
| `t7_tabel_hasil_uji_kelompok.csv` | RMSE, MAE, dan perbaikan terhadap *naive* data uji per kelompok (9 stasiun latih, 3 stasiun uji, semua) untuk *naive*, Ridge, RF (bagian 6.3) |
| `t7_tabel_hasil_uji_stasiun.csv` | RMSE dan MAE data uji per stasiun untuk tiga model |
| `t7_prediksi_uji.csv` | Prediksi dan nilai sebenarnya tiap baris uji (stasiun, kelompok, aktual, *naive*, Ridge, RF), untuk analisis kesalahan Tahap 7 |
| `t7_tabel_galat_musim.csv`, `t7_tabel_galat_jam.csv`, `t7_tabel_galat_rentang.csv`, `t7_tabel_galat_tinggi.csv` | Galat Ridge dan *naive* per musim, jam, rentang konsentrasi, dan deteksi jam di atas 150 dan 250 (Tahap 7, notebook 7.2) |
| `t7_tabel_profil_salah_besar.csv`, `t7_tabel_kalibrasi_uji.csv` | Profil 10% galat terbesar lawan sisanya; rata-rata aktual per kelompok prediksi (notebook 7.2 dan 7.3) |
| `t7_tabel_kepentingan_fitur.csv` | Kenaikan RMSE uji bila kelompok fitur diacak (*permutation importance* per kelompok, Ridge), Tahap 7, notebook 7.1 |
| `t7_tabel_per_stasiun.csv` | Rata-rata PM2.5, RMSE Ridge dan *naive*, jam aktual di atas 150, deteksi Ridge dan *naive*, perbaikan RMSE per stasiun (12 stasiun), dari prediksi uji tersimpan, Tahap 7, notebook 7.4 |
| `t7_tabel_hasil_uji_sd_stasiun.csv` | Rata-rata dan sd antar stasiun untuk RMSE dan MAE data uji (9 stasiun latih, 3 stasiun uji, semua) |
| `x1_tabel_lag_rolling_ringkas.csv`, `x1_tabel_lag_rolling_per_fold.csv` | Eksplorasi pasca-tahap 6 (hanya validasi, data uji tidak dibuka): RMSE, MAE, RMSE latih, dan selisih berpasangan terhadap F1 untuk empat himpunan fitur (F1; F1 + sd dan riwayat panjang PM2.5; F1 + *lag*, *rolling mean*, *rolling sd* ko-polutan; semuanya) pada Ridge dan RF beku, per *fold* dan ringkasan. Bagian X1 *notebook* |
| `x1_tabel_learning_curve.csv`, `x1_tabel_learning_curve_per_fold.csv`, `x1_tabel_learning_curve_aturan.csv`, `x1_tabel_celah_berpasangan.csv` | Eksplorasi pasca-tahap 6 (hanya validasi): *learning curve* Ridge dan RF untuk himpunan fitur S0, S1, S3 (RMSE latih dan validasi pada 10 sampai 100 persen data latih terbaru, ringkasan dan per *fold*), aturan baca 6.1 per himpunan, dan pelebaran celah latih-validasi berpasangan terhadap S0. Bagian X1.4 dan X1.5 *notebook* |
| `x2_tabel_siklik_kalender_ringkas.csv`, `x2_tabel_siklik_kalender_per_fold.csv` | Eksplorasi 2 pasca-tahap 6 (hanya validasi, data uji tidak dibuka): RMSE, MAE, RMSE latih, dan selisih berpasangan terhadap F1 untuk empat himpunan fitur (F1; F1 + siklik tambahan; F1 + kalender; semuanya) pada Ridge dan RF beku, per *fold* dan ringkasan. Bagian X2.2 dan X2.3 *notebook* |
| `x2_tabel_learning_curve.csv`, `x2_tabel_learning_curve_per_fold.csv`, `x2_tabel_learning_curve_aturan.csv`, `x2_tabel_celah_berpasangan.csv` | Eksplorasi 2 pasca-tahap 6 (hanya validasi): *learning curve* Ridge dan RF untuk S0, K1, K2, K3, aturan baca 6.1 per himpunan, dan pelebaran celah latih-validasi berpasangan terhadap S0. Bagian X2.4 dan X2.5 *notebook* |
| `xd_tabel_temp_dewp_ringkas.csv`, `xd_tabel_temp_dewp_per_fold.csv`, `xd_tabel_temp_dewp_seed_rf.csv` | Eksplorasi 3 pasca-tahap 6 (hanya validasi, data uji tidak dibuka): RMSE, MAE, RMSE latih, dan selisih berpasangan terhadap F1 untuk F1 dan F1 + TEMP dikurangi DEWP pada Ridge dan RF beku (tiga *seed* RF), per *fold* dan ringkasan. Bagian XD.2 dan XD.3 *notebook* |
| `xd_tabel_learning_curve.csv`, `xd_tabel_learning_curve_per_fold.csv`, `xd_tabel_learning_curve_aturan.csv` | Eksplorasi 3 pasca-tahap 6 (hanya validasi): *learning curve* Ridge dan RF untuk F1 dan F1 + TEMP dikurangi DEWP, aturan baca 6.1, dan pelebaran celah latih-validasi berpasangan. Bagian XD.4 *notebook* |
| `x_musim_tabel_ringkas.csv`, `x_musim_tabel_per_fold.csv` | Eksplorasi interaksi musim (hanya validasi, data uji tidak dibuka): RMSE, MAE, RMSE latih, dan selisih berpasangan terhadap F1 untuk S0, M1 sampai M4, dan model terpisah per musim (P) pada Ridge dan RF beku, per *fold* dan ringkasan. Bagian XM.3 dan XM.4 *notebook* |
| `x_musim_tabel_galat_per_musim_s0.csv`, `x_musim_tabel_selisih_per_musim.csv`, `x_musim_tabel_dingin_fold_ada_musim.csv`, `x_musim_tabel_baris_per_musim.csv`, `x_musim_tabel_cakupan_model_musim.csv` | Eksplorasi interaksi musim: galat S0 dan *naive* per musim, selisih RMSE terhadap S0 per musim, selisih musim dingin pada *fold* 3 dan 5 (dihitung sesudah melihat hasil, eksploratif), jumlah baris latih dan validasi per musim per *fold*, dan cakupan model per musim. Bagian XM.3, XM.4, XM.4b |
| `x_musim_tabel_learning_curve.csv`, `x_musim_tabel_learning_curve_per_fold.csv`, `x_musim_tabel_learning_curve_aturan.csv` | Eksplorasi interaksi musim (hanya validasi): *learning curve* Ridge dan RF untuk S0, M2, M3, M4, ringkasan, per *fold*, dan aturan baca 6.1 serta pelebaran celah terhadap S0. Bagian XM.5 *notebook* |
| `xn_tabel_tetangga_ringkas.csv`, `xn_tabel_tetangga_per_fold.csv`, `xn_tabel_tetangga_korelasi_dipilih.csv`, `xn_tabel_learning_curve.csv`, `xn_tabel_learning_curve_per_fold.csv`, `xn_tabel_learning_curve_aturan.csv` | Eksplorasi fitur stasiun tetangga (hanya validasi di 9 stasiun latih, data uji dan stasiun uji tidak dibuka): RMSE, MAE, RMSE latih, dan selisih berpasangan terhadap F1 untuk S0, N1 (rata-rata 8 tetangga), N2 (tetangga terdekat), N3 (korelasi tertinggi) pada Ridge dan RF beku, tetangga berkorelasi tertinggi yang dipilih per *fold*, serta *learning curve* dan aturan baca 6.1. Bagian XN.1 sampai XN.4 *notebook* |

**Catatan 21 Nov 2026:** lima tabel (`t2_tabel_distribusi_stasiun`, `t2_tabel_ffill`, `t2_tabel_nilai_hilang`, `t2_tabel_ringkas_stasiun`, `t4_tabel_baseline`) dibuat dari jalan penuh *notebook* desain 9/3. `t2_tabel_transfer.csv` (RMSE model Tiantan di stasiun lain) adalah sisa pilot dan tidak dibuat lagi oleh *notebook* 9/3.

Tabel ditimpa setiap *notebook* dijalankan.
