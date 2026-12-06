"""Menyusun semua gambar learning curve percobaan underfitting menjadi satu gambar panel.
Tidak ada angka baru: setiap panel adalah PNG yang sudah ada di Hasil/Gambar/."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

D = os.path.dirname(os.path.abspath(__file__))
PANEL = [
    ("A. S0, fitur awal", "t6_02_learning_curve.png"),
    ("B. Percobaan 1: lag dan rolling", "x1_02_learning_curve_lag_rolling.png"),
    ("C. Percobaan 2: siklik dan kalender", "x2_02_learning_curve_siklik_kalender.png"),
    ("D. Percobaan 3: TEMP dikurangi DEWP", "xd_02_learning_curve_temp_dewp.png"),
    ("E. Percobaan 4: interaksi musim", "x_musim_02_learning_curve.png"),
    ("F. Percobaan 5: stasiun tetangga", "xn_02_learning_curve_tetangga.png"),
    ("G. Percobaan 6A: gradient boosting", "gb_01_learning_curve_lgbm_vs_ridge_rf.png"),
    ("H. Percobaan 6B: jaringan saraf", "x6b_03_learning_curve_nn.png"),
    ("I. Percobaan 6C: target, bobot, stasiun", "x6c_02_learning_curve_bobot_dan_stasiun.png"),
    ("J. Percobaan 6D: per horizon", "x6d_02_learning_curve_per_horizon.png"),
    ("K. Percobaan 6D: batas atas cuaca (bocor, alat ukur)", "x6d_03_batas_atas_cuaca.png"),
    ("L. Percobaan 6E: ensemble", "x6e_02_learning_curve_model_ensemble.png"),
]
kol, baris = 2, 6
fig, axs = plt.subplots(baris, kol, figsize=(16, 4.2 * baris), dpi=150)
for ax, (judul, f) in zip(axs.ravel(), PANEL):
    ax.imshow(mpimg.imread(os.path.join(D, f)))
    ax.set_title(judul, fontsize=13, fontweight="bold", loc="left")
    ax.axis("off")
fig.tight_layout()
fig.savefig(os.path.join(D, "x_kurva_gabungan_percobaan.png"), dpi=150, facecolor="white")
