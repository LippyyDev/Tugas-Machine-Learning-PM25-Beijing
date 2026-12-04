# Tugas Machine Learning: Peramalan PM2.5 Beijing

Proyek individu mata kuliah Pembelajaran Mesin, S2 Teknik Informatika, Universitas Hasanuddin.

- **Mahasiswa:** Muhammad Alif Qadri (D082261018)
- **Topik:** peramalan konsentrasi PM2.5
- **Dataset:** [Beijing Multi-Site Air Quality (UCI)](https://archive.ics.uci.edu/dataset/501), 12 stasiun, data per jam, Maret 2013 sampai Februari 2017
- **Jenis tugas:** regresi deret waktu
- **Tantangan wajib:** nilai hilang pada sensor, validasi berurutan waktu, uji model di stasiun lain (pergeseran distribusi)
- **Desain evaluasi (16 Nov 2026):** 9 stasiun latih dan 3 stasiun uji, uji = 20% periode terakhir dari 12 stasiun

## Struktur folder

| Folder | Isi |
|---|---|
| `Data` | `Data Mentah`: 12 CSV, satu per stasiun (`Aotizhongxin.csv`, `Changping.csv`, dan seterusnya). `Data Olahan`: fitur hasil tahap 2, dikosongkan 16 Nov 2026 dan dibuat ulang saat *notebook* dijalankan lagi |
| `Notebook` | *Notebook* utama "Peramalan PM2.5 Beijing 24 Jam ke Depan", tujuh tahap sesuai presentasi (rumusan, EDA dan praproses, skema validasi, *baseline*, model lanjutan Ridge dan pembanding *random forest*, evaluasi dan diagnosis, analisis kesalahan dan etika) |
| `Proposal` | Draf proposal (Markdown) dan catatan verifikasi referensi. PDF 1 sampai 2 halaman belum dibuat |
| `Laporan` | Laporan akhir PDF 8 sampai 12 halaman, deklarasi penggunaan AI, dan ringkasan hasil per tahapan |
| `Presentasi` | Slide web 9 halaman (Tahap 1 sampai 7 dan kesimpulan) dan peragaan interaktif input, output, dan RMSE |
| `Hasil` | Gambar dan tabel keluaran (`Gambar`, `Tabel`) |
| `Referensi` | PDF referensi [2] sampai [5] berlisensi terbuka beserta daftar pustaka IEEE |
| `Konteks` | Ringkasan panduan tugas, panduan dosen (PDF), dan catatan kerja |

## Cara menjalankan

1. Pasang Python 3.10 atau lebih baru dengan `numpy`, `pandas`, `scikit-learn`, `matplotlib`, dan `jupyter`.
2. Buka `Notebook/Peramalan PM2.5 Beijing 24 Jam ke Depan.ipynb`.
3. Pilih *Restart & Run All*.

`SEED = 42` ditetapkan di sel pertama, dan versi pustaka dicetak di sana.

*Notebook* ini (tujuh tahap, Tahap 1 sampai 7) membaca data dari folder Google Drive pemilik jika ada, lalu dari `Data/Data Mentah` (bisa dijalankan dari akar repo atau dari folder `Notebook`), dan jika keduanya tidak ada mengunduh repositori ini secara otomatis. Keluarannya langsung ditulis ke `Hasil/Gambar`, `Hasil/Tabel`, dan `Data/Data Olahan`. Hasil ringkasnya ada di `Laporan/Ringkasan Hasil Per Tahapan.md`.

## Catatan

Berkas yang dikumpulkan nanti diberi nama sesuai ketentuan dosen (`NIM_Nama_ProyekML`).
