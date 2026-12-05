# Penelitian Terkait: Peramalan PM2.5 24 Jam ke Depan

Dicek 5 Des 2026 lewat pencarian web. Semua angka diambil dari makalah atau halaman sumber, bukan hasil proyek ini, kecuali yang diberi tanda "hitungan". Hasil proyek sebagai pembanding: Ridge RMSE 72,83 dan *random forest* 72,91 pada validasi berurutan lima *fold*, *naive* 86,82 (Ridge sekitar 16,1% lebih baik, hitungan).

**Temuan utama.** Saya tidak menemukan penelitian yang memakai protokol sebanding (data UCI Beijing Multi-Site, horizon 24 jam, validasi berurutan, hanya masukan sampai jam t) dan melaporkan RMSE yang jelas lebih baik. Dua hasil terdekat justru sejalan dengan proyek ini: Ridge terbaik dengan perbaikan sekitar 16 sampai 19% atas *persistence*, dan model yang lebih rumit tidak mengungguli model linear. RMSE yang jauh lebih kecil muncul hanya pada penelitian yang memakai data lain, rata-rata kota, pembagian acak, atau masukan prakiraan dari luar berkas CSV, sehingga tidak sebanding.

## Tabel ringkas

*Persistence* berarti nilai jam t dipakai sebagai tebakan t+24. "Batas info" berarti penulis menyebut plateau, batas kinerja, atau horizon 24 jam lebih tidak pasti (bukan istilah *underfitting*). Tanda ⚠ berarti RMSE tidak sebanding dengan proyek ini.

| Rujukan | *Dataset* | Horizon | Validasi | RMSE | vs *persistence* | Batas info? | Catatan |
|---|---|---|---|---|---|---|---|
| [1] Wang dan Du 2026 (*preprint*) | UCI Beijing, 12 stasiun | 24 jam | Berurutan, 4 *fold* ekspansif | Ridge 81,87; *Elastic Net* 80,83; XGBoost 82,66; *persistence* 98,15 | Ridge 16,6%; XGBoost 15,8% (hitungan) | Pola plateau, istilah tidak dipakai | Paling dekat dengan proyek. Pohon tidak mengalahkan Ridge. Pembagian dan stasiun berbeda, jadi angka mutlak tidak sebanding |
| [2] Erik-Bra (repositori GitHub, tanpa telaah sejawat) | UCI Beijing, 12 stasiun | 1, 6, 12, 24 jam | Berurutan (proporsi tidak dinyatakan) | Ridge 73,74 (terbaik di 24 jam) | 19,2% (angka penulis); LSTM tidak melampaui model klasik terbaik | Tidak dibaca | Hasil sangat mirip proyek ini. Bukan makalah, hanya pembanding. Protokol rinci tidak terbaca |
| [3] Wu dan Qu 2026 | UCI Beijing, 12 stasiun | 1, 6, 24 jam | Berurutan + uji stasiun tak dilihat | Di 6 jam: CatBoost 51,24. Angka 24 jam tidak terbaca | 6 jam: 6,73%. Stasiun tak dilihat: 5,65% | Ya, 24 jam disebut "lebih tidak pasti" | Hanya abstrak (akses berbayar). Uji stasiun lain mirip tantangan dosen |
| [4] Shukla dan Goel 2026 | UCI Beijing, 12 stasiun | 1 sampai 24 jam | Tidak dinyatakan di halaman yang terbaca | 24 jam tidak terbaca | Sekitar 17% di 24 jam (abstrak), LSTM dan STGNN | Tidak | Hanya abstrak. Di 1 jam LSTM 23,81 dan STGNN 27,69 justru lebih buruk dari *persistence* 19,61, jadi graf stasiun tidak terbukti membantu |
| [5] Chisilev dan Pelican 2026 | Stasiun EEA Eropa, 38 stasiun, 2018 sampai 2024 | 1, 3, 6, 12, 24 jam | Berurutan: latih 2018 sampai 2022, uji 2023 sampai 2024 | 24 jam: XGBoost 5,93 ⚠ | Sekitar 17% | Ya, "batas kinerja serupa" di horizon panjang, dua model teratas tidak berbeda nyata | Skala berbeda (Eropa). Perbaikan relatif sekitar 17% hampir sama dengan [1] dan [2] |
| [6] Cheng dkk. 2026 | Rata-rata 4 kota Cina, 2023 sampai 2024 | 1, 6, 12, 24, 48 jam | Berurutan 70/15/15 | 24 jam: GRU 21,81; AFGN 22,17 ⚠ | *Persistence* hanya di 6 jam; GRU di 6 jam sama dengan *persistence* | Tidak, tetapi model baru kalah dari GRU di 24 jam | Rata-rata kota dan periode berbeda, RMSE jauh lebih kecil karena skala. Periode uji sudah dipakai saat pengembangan |
| [7] Lee dkk. 2022 | Seoul | D+1, D+2 (rata-rata 6 jam) | Berurutan | DNN dengan prakiraan 9,0 lawan CMAQ 11,2 ⚠ | Tanpa prakiraan, DNN lebih buruk dari CMAQ di D+1 | Tidak | **Butuh prakiraan cuaca dan kimia dari luar CSV.** Satu musim dingin untuk uji |
| [8] Pérez-Carrasquilla dkk. 2023 | Lembah Aburrá, Kolombia | Rata-rata 24 jam | Berurutan | Angka tidak saya ekstrak | Tidak ada | Tidak | Memakai prakiraan GFS dan satelit, 269 fitur. Tidak sebanding |
| [9] Chimla dkk. 2025 | Keluaran WRF-Chem dan satelit | 24 jam | Periode uji berpolusi tinggi dipilih | RF 27,6 ± 5,0 ⚠ | Tidak ada | Tidak | Memakai keluaran WRF-Chem. Pemilihan periode uji bisa menggeser skor |
| [10] Gao dkk. 2025 | 80 stasiun Beijing-Tianjin-Hebei, 2020 | 7 hari | Berurutan | *Stacking* 7,74 ⚠ | Tidak ada | Tidak | RMSE kecil, tetapi meta-pembelajar dilatih dari prediksi dalam-sampel dan memakai ERA5. **Risiko bocor** dan bukan 24 jam |
| [11] Liu dkk. 2026 | Beijing, rata-rata kota, 2020 sampai 2021 | 1 sampai 10 jam | Tampak acak, normalisasi dan interpolasi sebelum pembagian | 1 langkah 9,85 ⚠ | Tidak ada | Tidak | **Risiko bocor tinggi.** Bukan 24 jam |
| [12] Chauhan dkk. 2026; Cheng dan Zhang 2026; Li dkk. 2022; Milli 2025 | UCI Beijing (Cheng dan Zhang: stasiun tunggal) | Terutama 1 jam (Li: sampai 48 jam; Milli: tidak dinyatakan) | Berurutan 80/20 (Li: tidak dinyatakan) | 21,66; 16,92; 18,90 (1 langkah) dan 37,33 (13 sampai 18 jam); Extra Trees 18,68 ⚠ | Tidak ada. *Persistence* 1 jam saja sudah sekitar 21,4 [1] | Tidak | Bukan 24 jam. Cheng dan Zhang menguraikan deret uji secara terpisah, bocor untuk peramalan. Tidak boleh dibandingkan dengan proyek ini |

## Daftar pustaka

Kuartil Scopus: **belum dicek** untuk semua rujukan (SCImago tidak bisa diakses dari sesi ini), jadi periksa manual sebelum dikutip. Yang ditandai "abstrak" hanya dibaca dari abstrak atau ringkasan halaman. Tidak ada rujukan yang berlabel [Terverifikasi].

[1] Y. Wang dan R. Du, "Same-hour estimation and multi-horizon forecasting of PM2.5 in Beijing: Model comparison and feature-group contributions," arXiv:2607.07279, 2026. [Open Access] [Penelitian Terbaru, *preprint*] [Sebagian]. Tidak memenuhi aturan Scopus atau IEEE, hanya pembanding.

[2] Erik-Bra, "air-quality-forecasting-benchmark," repositori GitHub, 2026. https://github.com/Erik-Bra/air-quality-forecasting-benchmark. [Open Access] [Penelitian Terbaru, bukan makalah] [Sebagian] (README dibaca, kode tidak). Tidak memenuhi aturan sitasi, hanya pembanding informal.

[3] Y. Wu dan Y. Qu, "Interpretable short-term PM2.5 forecasting using meteorology-pollution coupling across multiple Beijing monitoring stations," *Environ. Monit. Assess.*, vol. 198, art. 938, 2026, doi: 10.1007/s10661-026-15799-9. [Terbatas] [Penelitian Terbaru] [Sebagian] (abstrak).

[4] S. Shukla dan G. Goel, "Does a station graph help? Multi-horizon PM2.5 forecasting at twelve Beijing monitoring stations," *Int. J. Comput. Sci. Eng.*, vol. 14, no. 11, hlm. 27–37, 2026, doi: 10.26438/ijcse.v14i11.7606. [Open Access, belum dicek] [Penelitian Terbaru] [Sebagian] (abstrak). Indeks Scopus jurnal ini belum dicek dan mungkin tidak memenuhi aturan sitasi.

[5] B. I. Chisilev dan E. Pelican, "Assessment of machine learning methods for urban air pollution forecasting," *Stoch. Environ. Res. Risk Assess.*, vol. 40, art. 205, 2026, doi: 10.1007/s00477-026-03331-x. [Open Access, belum dicek] [Penelitian Terbaru] [Sebagian] (halaman dibaca sebagian, daftar penulis perlu dicek ke PDF karena repositori data atas nama orang lain).

[6] S. Cheng, X. Wen, J. Xiao, W. Fan, dan C. Zhou, "Hourly PM2.5 forecasting for sustainable urban air quality management through multiresolution learning and environmental context," *Sustainability*, vol. 18, no. 20, art. 10531, 2026, doi: 10.3390/su182010531. [Open Access] [Penelitian Terbaru] [Sebagian].

[7] J.-B. Lee *et al.*, "Development of a deep neural network for predicting 6 h average PM2.5 concentrations up to 2 subsequent days using various training data," *Geosci. Model Dev.*, vol. 15, no. 9, hlm. 3797–3813, 2022, doi: 10.5194/gmd-15-3797-2022. [Open Access] [Penelitian Terbaru] [Sebagian] (metadata cocok dengan Crossref pada riset 5 Des).

[8] J. S. Pérez-Carrasquilla *et al.*, "Forecasting 24 h averaged PM2.5 concentration in the Aburrá Valley using tree-based machine learning models, global forecasts, and satellite information," *Adv. Stat. Climatol. Meteorol. Oceanogr.*, vol. 9, no. 2, hlm. 121–135, 2023, doi: 10.5194/ascmo-9-121-2023. [Open Access] [Penelitian Terbaru] [Sebagian].

[9] S. Chimla, C. Chotamonsak, dan T. Chaipimonplin, "Integration of WRF-Chem model-based, satellite-based, and ground-based observation data to predict PM2.5 concentration by machine learning approach," *Atmosphere*, vol. 16, no. 11, art. 1304, 2025, doi: 10.3390/atmos16111304. [Open Access] [Penelitian Terbaru] [Sebagian].

[10] X. Gao *et al.*, "PM2.5 concentration 7-day prediction in the Beijing–Tianjin–Hebei region using a novel stacking framework," *Sci. Rep.*, vol. 15, art. 20731, 2025, doi: 10.1038/s41598-025-07719-7. [Open Access] [Penelitian Terbaru] [Sebagian].

[11] M. Liu, B. Jiang, E. Tian, J. Fan, F. Wang, dan D. Li, "Hybrid network models based on SHAP interpretability for PM2.5 concentration prediction: A case study of Beijing," *Atmosphere*, vol. 17, no. 11, art. 1083, 2026, doi: 10.3390/atmos17111083. [Open Access] [Penelitian Terbaru] [Sebagian].

[12a] A. Chauhan, G. Kumar, dan H. K. Shakya, "Interpretable spatio-temporal graph neural networks for air quality prediction under real-world multi-station monitoring data," *Sci. Rep.*, vol. 16, art. 40038, 2026, doi: 10.1038/s41598-026-66494-1. [Open Access] [Sebagian].

[12b] Y. Cheng dan C. Zhang, "Forecasting of PM2.5 concentration based on variational mode decomposition and deep learning," *Sci. Rep.*, vol. 16, art. 25647, 2026, doi: 10.1038/s41598-026-56223-z. [Open Access] [Terverifikasi untuk isi yang dibaca, kuartil belum dicek].

[12c] D. Li, J. Liu, dan Y. Zhao, "Prediction of multi-site PM2.5 concentrations in Beijing using CNN-Bi LSTM with CBAM," *Atmosphere*, vol. 13, no. 10, art. 1719, 2022, doi: 10.3390/atmos13101719. [Open Access] [Sebagian].

[12d] M. Milli, "Designing a residual-enhanced hybrid Prophet–LSTM framework for urban air pollution forecasting in Beijing," *Sci. Rep.*, vol. 15, art. 43646, 2025, doi: 10.1038/s41598-025-27510-y. [Open Access] [Sebagian] (bagian hasil terpotong).

## Kesimpulan

Tidak ada penelitian 24 jam yang sebanding dan jelas lebih baik dari hasil proyek ini. Hanya [1] dan [2] yang memakai data dan horizon yang sama dengan validasi berurutan, dan keduanya menunjukkan pola yang sama: Ridge (RMSE 81,87 dan 73,74) setara atau lebih baik daripada model pohon dan jaringan saraf, dengan perbaikan 16 sampai 19% atas *persistence*, sedangkan angka proyek ini (72,83 dengan perbaikan sekitar 16%) berada di rentang itu. Karena pembagian data dan stasiunnya berbeda, ini bukan bukti bahwa model kita lebih baik atau lebih buruk. Penelitian yang tampak jauh lebih baik ([6], [10], [11], [12]) memakai rata-rata kota, periode atau lokasi lain, horizon lebih pendek, atau pembagian dan pra-pemrosesan yang berisiko bocor, sedangkan hasil yang benar-benar meningkat pada 24 jam ([7], [8], [9]) membutuhkan prakiraan cuaca atau kimia dari luar CSV. Tiga penelitian ([3], [5], [6]) juga mengisyaratkan bahwa 24 jam adalah batas yang sulit ditembus, yang konsisten dengan dugaan bahwa plateau di proyek ini lebih mungkin batas informasi daripada kekurangan kapasitas model. Tingkat keyakinan: sedang, sekitar 70%, karena pencarian hanya lewat web (bukan basis data Scopus), beberapa rujukan hanya dibaca dari abstrak atau ringkasan halaman, dan tidak ada rujukan yang kuartilnya sudah dicek.
