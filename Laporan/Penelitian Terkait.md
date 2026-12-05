# Penelitian Terkait: Peramalan PM2.5 dengan Dataset Beijing Multi-Site

Dicek 5 Des 2026 lewat pencarian web. Hanya penelitian yang memakai *dataset* UCI Beijing Multi-Site Air Quality (12 stasiun, 2013 sampai 2017) yang dimasukkan ke tabel. Angka pada baris [1] sampai [6] diambil dari makalah atau halaman sumber, sedangkan baris terakhir adalah hasil proyek ini sendiri. Pembanding proyek: Ridge RMSE 72,83 dan *random forest* 72,91 pada horizon 24 jam dengan validasi berurutan lima *fold*, sedangkan *naive* (*persistence*, nilai jam t dipakai sebagai tebakan t+24) 86,82. RMSE antarpenelitian hanya sebanding bila horizon, pembagian data, dan stasiunnya sama.

| Rujukan | Horizon | RMSE | Underfitting disebut? | Catatan |
|---|---|---|---|---|
| [1] Wang dan Du 2026 (*preprint*) | 24 jam | Ridge 81,87; XGBoost 82,66; *persistence* 98,15 | Tidak memakai istilahnya, tetapi polanya plateau | Validasi berurutan 4 *fold*. Ridge 16,6% lebih baik dari *persistence*, pohon tidak mengalahkan Ridge. Paling dekat dengan proyek, tetapi pembagian data berbeda |
| [2] Erik-Bra 2026 (repositori GitHub) | 1, 6, 12, 24 jam | Ridge 73,74 (terbaik di 24 jam) | Tidak dibaca | Bukan makalah. Ridge 19,2% lebih baik dari *persistence* (angka penulis), LSTM tidak mengungguli. Protokol rinci tidak terbaca |
| [3] Wu dan Qu 2026 | 1, 6, 24 jam | 6 jam: CatBoost 51,24. Angka 24 jam tidak terbaca | Tidak memakai istilahnya, tetapi menyebut 24 jam "lebih tidak pasti" | Hanya abstrak. Memakai uji pada stasiun yang tidak dilihat, mirip tantangan dosen (perbaikan 5,65%) |
| [4] Shukla dan Goel 2026 | 1 sampai 24 jam | 24 jam tidak terbaca. Pada 1 jam LSTM 23,81 dan STGNN 27,69 | Tidak | Hanya abstrak. Perbaikan sekitar 17% di 24 jam. Pada 1 jam kedua model justru kalah dari *persistence* (19,61), jadi graf stasiun tidak terbukti membantu |
| [5] Li dkk. 2022 | 1 sampai 48 jam | 1 langkah 18,90; 13 sampai 18 jam 37,33 | Tidak | Pembagian 80/20 berurutan. Tidak ada angka 24 jam yang terbaca, jadi tidak sebanding |
| [6] Badouch dan Belhoucine 2026 | 1 jam | Rata-rata 12 stasiun: XGBoost 11,67; GCN+Transformer 15,07 | Tidak | Pembagian berurutan 70/15/15, hanya 1 jam, tanpa *persistence*. Tidak sebanding dengan horizon 24 jam |
| Penelitian ini (Alif, 2026) | 24 jam | Ridge 72,83; *random forest* 72,91; *naive* 86,82 | Ya, diduga; belum terbukti (lebih mungkin batas informasi) | *Dataset* sama (UCI Beijing Multi-Site). Validasi berurutan `TimeSeriesSplit` 5 *fold* dengan `gap`=24 di 9 stasiun latih. Periode uji dan stasiun berbeda dengan makalah lain, sehingga RMSE tidak sebanding langsung. Ridge 16,1% lebih baik dari *naive* |

## Daftar pustaka

Kuartil Scopus belum dicek untuk semua rujukan (SCImago tidak bisa diakses dari sesi ini), jadi periksa manual sebelum dikutip. Tidak ada rujukan yang berlabel [Terverifikasi]. [Sebagian] berarti hanya abstrak atau sebagian halaman yang dibaca.

[1] Y. Wang dan R. Du, "Same-hour estimation and multi-horizon forecasting of PM2.5 in Beijing: Model comparison and feature-group contributions," arXiv:2607.07279, 2026. [Open Access] [Penelitian Terbaru, *preprint*] [Sebagian]. Tidak memenuhi aturan Scopus atau IEEE, hanya pembanding.

[2] Erik-Bra, "air-quality-forecasting-benchmark," repositori GitHub, 2026. [Daring]. Tersedia: https://github.com/Erik-Bra/air-quality-forecasting-benchmark. [Open Access] [Penelitian Terbaru, bukan makalah] [Sebagian] (README dibaca, kode tidak). Tidak memenuhi aturan sitasi, hanya pembanding informal.

[3] Y. Wu dan Y. Qu, "Interpretable short-term PM2.5 forecasting using meteorology-pollution coupling across multiple Beijing monitoring stations," *Environ. Monit. Assess.*, vol. 198, art. 938, 2026, doi: 10.1007/s10661-026-15799-9. [Terbatas] [Penelitian Terbaru] [Sebagian] (abstrak).

[4] S. Shukla dan G. Goel, "Does a station graph help? Multi-horizon PM2.5 forecasting at twelve Beijing monitoring stations," *Int. J. Comput. Sci. Eng.*, vol. 14, no. 11, hlm. 27–37, 2026, doi: 10.26438/ijcse.v14i11.7606. [Open Access, belum dicek] [Penelitian Terbaru] [Sebagian] (abstrak). Indeks Scopus jurnal ini belum dicek dan mungkin tidak memenuhi aturan sitasi.

[5] D. Li, J. Liu, dan Y. Zhao, "Prediction of multi-site PM2.5 concentrations in Beijing using CNN-Bi LSTM with CBAM," *Atmosphere*, vol. 13, no. 10, art. 1719, 2022, doi: 10.3390/atmos13101719. [Open Access] [Penelitian Terbaru] [Sebagian] (dataset, pembagian, dan RMSE dibaca dari teks halaman, tabel horizon 13 sampai 48 jam tidak terbaca).

[6] A. Badouch dan K. Belhoucine, "Benchmarking deep learning for PM2.5 forecasting in IoT-based smart cities: GCN spatial encoding and transformer temporal modeling," *Int. J. Adv. Comput. Sci. Appl.*, vol. 17, no. 5, 2026. [Open Access, belum dicek] [Penelitian Terbaru] [Sebagian] (DOI tidak tertera pada berkas yang dibaca). Indeks Scopus belum dicek.

## Konteks di luar dataset ini

Perbaikan di 24 jam yang jelas lebih besar, sejauh yang saya temukan, memakai masukan di luar berkas CSV. Contohnya Lee dkk. di Seoul (J.-B. Lee *et al.*, *Geosci. Model Dev.*, vol. 15, no. 9, hlm. 3797–3813, 2022, doi: 10.5194/gmd-15-3797-2022; [Open Access] [Sebagian]) yang memakai prakiraan cuaca dan kimia dari model numerik. Ini sejalan dengan batas atas cuaca t+h pada Percobaan 6D proyek ini, tetapi datanya berbeda dan tidak dibandingkan angkanya.

## Kesimpulan

Dari penelitian yang benar-benar memakai *dataset* ini, hanya [1] dan [2] yang melaporkan horizon 24 jam dengan validasi berurutan, dan keduanya menunjukkan pola yang sama dengan proyek ini: Ridge setara atau lebih baik daripada pohon dan jaringan saraf, dengan perbaikan sekitar 16 sampai 19% atas *persistence* (proyek ini sekitar 16%). Karena pembagian data dan stasiunnya berbeda, ini bukan bukti bahwa model kita lebih baik atau lebih buruk. Penelitian lain pada *dataset* ini ([5], [6]) berfokus pada horizon pendek sehingga RMSE-nya jauh lebih kecil dan tidak sebanding, sedangkan [3] dan [4] hanya terbaca dari abstrak. Saya tidak menemukan penelitian pada *dataset* ini yang jelas mengungguli hasil 24 jam proyek ini, tetapi pencarian saya terbatas pada web dan bukan basis data Scopus. Tingkat keyakinan: sedang, sekitar 65%, karena banyak rujukan hanya dibaca dari abstrak dan kuartil belum dicek.
