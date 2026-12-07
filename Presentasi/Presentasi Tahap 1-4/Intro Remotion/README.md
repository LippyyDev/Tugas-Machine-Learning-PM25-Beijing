# Intro 16 detik

Sumber Remotion untuk `ASET/intro-ai.mp4`, video 1920 × 1080, 30 fps, tepat 16 detik, berisi gambar dan suara. `INDEX.html` memutarnya layar penuh saat tombol Mulai presentasi ditekan (klik, Enter, atau Spasi), lalu pindah ke `SLIDE1.html`. Esc atau S melewatinya, dan `?intro=0` di alamat menonaktifkannya. Kartu slide di indeks tetap langsung membuka slide itu tanpa intro.

## Alur adegan

Urutan dan tempo mengikuti struktur video rujukan yang diberikan penulis (pembuka gelap, deretan titik cahaya, rangkaian adegan bergaya ilustrasi dengan gerak kamera menerus, satu lompatan menyapu, satu adegan kolase yang ditahan, kilatan, kilau, lalu logo yang menyala dan mengendap menjadi garis putih). Semua objek, gambar, huruf, logo, dan suara dibuat baru untuk proyek ini. Tidak ada aset, merek, logo, huruf khas, atau musik dari video rujukan.

| Detik | Adegan | Isi |
|---|---|---|
| 0,0 sampai 1,0 | Gelap | Hening dengan desis ruang |
| 1,0 sampai 2,5 | Enam titik | Enam polutan (PM2.5, PM10, SO2, NO2, CO, O3) menyala berwarna, memutih, menyatu jadi satu titik |
| 2,5 sampai 4,4 | Lambang | Lingkaran 16 distrik, 12 stasiun, sayap dari batang nilai, tulisan melingkar; kamera mendekat sambil berputar pelan |
| 4,3 sampai 6,0 | Pita stasiun | 12 pita deret waktu, satu per stasiun (nama stasiun dataset), kamera menyusur ke kanan |
| 5,8 sampai 7,6 | Kota berkabut | Tiga lapis gedung berparalaks, partikel PM2.5 makin padat, alat ukur (ilustrasi, tanpa angka) |
| 7,4 sampai 9,0 | Jendela ramalan | Bingkai berpilar, riwayat, garis putus t sampai t + 24 jam dengan pita ketidakpastian |
| 8,8 sampai 9,1 | Lompatan menyapu | Geser cepat dengan kabur gerak ke kolase |
| 9,0 sampai 10,7 | Kolase | Peta panas 12 × 24, t+24, batang RMSE, lima *fold* berurutan, sebar ramalan lawan nyata, pola empat musim |
| 10,6 sampai 11,7 | Kilatan | Kolase ditelan cahaya emas lalu gelap kebiruan |
| 11,5 sampai 12,4 | Kilau | Bintang empat sudut berpendar |
| 12,1 sampai 16,0 | Logo | Lencana "AI" menyala neon, mengendap jadi garis putih, kilau melintas, memudar ke latar slide |

Logo "AI" digambar sendiri dengan jalur SVG: huruf A dengan palang berupa garis ramalan, huruf I, dan satu titik sensor.

Angka pada kolase hanya dua: RMSE validasi 86,82 (*naive*) dan 72,83 (Ridge), keduanya sudah ada di slide 6 dan 7. Peta panas, sebar, pola musim, dan gauge adalah ilustrasi, bukan data model.

## Membangun ulang

Butuh Node 20 atau lebih baru, Python 3 dengan NumPy, dan ffmpeg.

```
cd "Intro Remotion"
npm install
mkdir -p out
npm run render      # out/video_senyap.mp4
npm run suara       # out/intro_suara.wav (sintesis dari gelombang dan derau)
npm run gabung      # tulis ../ASET/intro-ai.mp4
```

Bila Remotion tidak menemukan peramban, atur `REMOTION_BROWSER` ke jalur Chrome atau Chromium. Pratinjau interaktif: `npm run studio`. Font memakai Liberation Sans dan Liberation Mono atau cadangannya, jadi bentuk huruf kecil bisa sedikit berbeda antarmesin.

## Catatan

* Suara dibangkitkan dari gelombang sinus, derau yang disaring, dan lonceng sintetis (`audio/sintesis_suara.py`, benih acak tetap), tanpa sampel dan tanpa musik berhak cipta. Peramban membutuhkan interaksi pengguna untuk memutar suara, dan klik atau Enter pada Mulai presentasi sudah memenuhinya. Bila suara ditolak, intro diputar tanpa suara.
* Berkas memakai H.264 dan AAC agar bisa diputar di Chrome, Edge, Firefox, dan Safari.
