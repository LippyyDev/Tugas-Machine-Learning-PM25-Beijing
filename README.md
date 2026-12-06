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
| `Laporan` | Laporan akhir PDF 8 sampai 12 halaman, dan deklarasi penggunaan AI |
| `Presentasi` | Slide web 9 halaman (Tahap 1 sampai 7 dan kesimpulan) dan peragaan interaktif input, output, dan RMSE |
| `Hasil` | Gambar dan tabel keluaran (`Gambar`, `Tabel`) |
| `Konteks` | Ringkasan panduan tugas, panduan dosen (PDF), dan catatan kerja |
