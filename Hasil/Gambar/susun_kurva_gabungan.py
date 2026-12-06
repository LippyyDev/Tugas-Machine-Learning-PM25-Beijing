"""Menyusun semua gambar learning curve percobaan underfitting menjadi satu gambar panel.
Tidak ada angka baru: setiap panel adalah PNG yang sudah ada di Hasil/Gambar/.
Yang ditambahkan hanya judul dan definisi singkat per panel."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

D = os.path.dirname(os.path.abspath(__file__))
PANEL = [
    ("A. S0, fitur awal (acuan)",
     "Fitur dasar tanpa tambahan, pembanding semua percobaan.",
     "t6_02_learning_curve.png"),
    ("B. Percobaan 1: lag dan rolling",
     "PM2.5 beberapa jam lalu dan rata-rata bergulirnya.",
     "x1_02_learning_curve_lag_rolling.png"),
    ("C. Percobaan 2: siklik dan kalender",
     "Pola jam, hari, dan bulan.",
     "x2_02_learning_curve_siklik_kalender.png"),
    ("D. Percobaan 3: TEMP dikurangi DEWP",
     "Ukuran kelembapan udara (suhu dikurangi titik embun).",
     "xd_02_learning_curve_temp_dewp.png"),
    ("E. Percobaan 4: interaksi musim",
     "Model berperilaku beda tiap musim.",
     "x_musim_02_learning_curve.png"),
    ("F. Percobaan 5: stasiun tetangga",
     "Memakai PM2.5 stasiun lain sebagai fitur.",
     "xn_02_learning_curve_tetangga.png"),
    ("G. Percobaan 6A: gradient boosting",
     "Pohon bertahap, lebih lentur.",
     "gb_01_learning_curve_lgbm_vs_ridge_rf.png"),
    ("H. Percobaan 6B: jaringan saraf",
     "Jaringan saraf (MLP, GRU, TCN).",
     "x6b_03_learning_curve_nn.png"),
    ("I. Percobaan 6C: target, bobot, loss",
     "Mengubah cara belajar (target, bobot, loss).",
     "x6c_02_learning_curve_bobot_dan_stasiun.png"),
    ("J. Percobaan 6D: diagnosis per horizon",
     "Kemampuan model per jam ke depan (1 sampai 48 jam).",
     "x6d_02_learning_curve_per_horizon.png"),
    ("K. Percobaan 6D: batas atas bila cuaca t+24 diketahui",
     "Bocor secara desain, hanya alat ukur, bukan kinerja model.",
     "x6d_03_batas_atas_cuaca.png"),
    ("L. Percobaan 6E: ensemble",
     "Rata-rata beberapa model.",
     "x6e_02_learning_curve_model_ensemble.png"),
]
kol, baris = 2, 6
fig, axs = plt.subplots(baris, kol, figsize=(16, 4.2 * baris), dpi=150)
for ax, (judul, definisi, f) in zip(axs.ravel(), PANEL):
    ax.imshow(mpimg.imread(os.path.join(D, f)))
    ax.set_title(judul, fontsize=13, fontweight="bold", loc="left", pad=22)
    ax.text(0, 1.02, definisi, transform=ax.transAxes, fontsize=10.5, va="bottom", ha="left", color="#333333")
    ax.axis("off")
fig.tight_layout()
fig.savefig(os.path.join(D, "x_kurva_gabungan_percobaan.png"), dpi=150, facecolor="white")
