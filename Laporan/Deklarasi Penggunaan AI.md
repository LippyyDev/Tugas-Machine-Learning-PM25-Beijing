# Penggunaan AI

Kecerdasan buatan (AI) dipakai sebagai alat bantu pada beberapa bagian berikut. Keputusan isi, arah, dan pemeriksaan akhir tetap dilakukan sendiri oleh penulis.

| Bagian | Dikerjakan sendiri | Dibantu AI |
|---|---|---|
| Lain-lain | Keputusan dan pemeriksaan atas setiap perubahan di repositori | Pembuatan *commit*, penulisan README, dan penamaan berkas |
| Kode | Struktur sel *notebook* dan isi tiap tahap: rumusan masalah dan metrik, pemuatan dan praproses data, skema validasi dan penjagaan kebocoran, *baseline*, pemilihan Ridge dan *random forest*, evaluasi final, serta analisis galat dan etika. Keputusan desain 9 stasiun latih dan 3 stasiun uji, skema `TimeSeriesSplit` berjeda 24 jam, dan percobaan eksplorasi yang dijalankan | Penulisan kode pada sel-sel tersebut, termasuk *notebook* eksplorasi |
| Laporan | Penentuan isi dan pembahasan, penyimpanan hasil kesepakatan dalam draf, verifikasi referensi, dan interpretasi hasil | *Brainstorming*, pencarian jurnal atau artikel, perbaikan penulisan yang belum baku, penulisan ulang kalimat pada Laporan Akhir agar tidak terbaca kaku (Claude, 6 Desember 2026, dua putaran), serta perhitungan matematis yang sulit |
| Presentasi | Seluruh ide, penentuan isi, dan rancangan desain tiap slide, serta pemeriksaan dan revisi | Pembuatan slide web (HTML) sesuai arahan penulis, termasuk ilustrasi dan animasi; penyederhanaan slide 5 menjadi diagram alir kotak yang dimulai dari data yang sudah dipraproses, beserta rincian alur kerja tiap model dalam kotak-kotak langkah (Claude, 6 Desember 2026); penambahan langkah 06 pada slide 8 berisi delapan upaya mengatasi *underfitting* beserta grafik kurva validasi dan selisih RMSE yang disusun dari tabel hasil di repositori (Claude, 6 Desember 2026) |

Cara kerja pada tiap bagian:

- **Lain-lain.** AI membantu membuat *commit*, menulis README, dan menamai berkas. Penulis tetap menentukan isi dan memeriksa setiap perubahan.
- **Kode.** Penulis merancang alur dan struktur sel *notebook*, yaitu tahap apa yang ada, urutannya, dan apa yang diisi pada tiap sel, lalu AI menuliskan kodenya. Penulis memutuskan desain evaluasi (9 stasiun latih, 3 stasiun uji, validasi berurutan waktu, data uji dibuka satu kali) dan memeriksa hasil eksekusi. Semua angka berasal dari eksekusi kode, bukan dari AI.
- **Laporan.** Isi dan pembahasan didiskusikan terlebih dahulu, dan hasil *brainstorming* yang disepakati disimpan dalam draf. AI kemudian mencari jurnal atau artikel yang sesuai. Penulis memverifikasi setiap referensi secara manual, dan referensi yang belum sesuai diganti dengan hasil pencarian lain. AI juga membantu memperbaiki penulisan yang belum baku serta perhitungan matematis yang sulit. Pada 6 Desember 2026, AI (Claude) menulis ulang kalimat pada Laporan Akhir dalam dua putaran, karena hasil pemeriksaan teks oleh penulis menunjukkan gaya yang terlalu seragam dan skornya masih tinggi setelah putaran pertama. Putaran kedua juga memangkas pengulangan antarbagian. Angka, hasil, sitasi, dan makna tidak diubah, dan penulis memeriksa hasilnya. Perhitungan manual tetap dikerjakan penulis sendiri.
- **Presentasi.** Seluruh ide berasal dari penulis, mulai dari isi hingga rancangan desain tiap slide. AI hanya mewujudkannya menjadi slide web sesuai arahan, termasuk ilustrasi dan animasi. Setiap slide diperiksa dan direvisi oleh penulis jika diperlukan.
