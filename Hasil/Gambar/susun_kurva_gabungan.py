"""Menyusun semua gambar learning curve percobaan underfitting menjadi satu gambar panel.
Tidak ada angka baru: setiap panel adalah PNG yang sudah ada di Hasil/Gambar/.
Yang ditambahkan hanya judul, definisi singkat, dan cara membaca kurva."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

D = os.path.dirname(os.path.abspath(__file__))
PANEL = [
    ("A. S0 (acuan): fitur awal",
     "Fitur dasar tanpa tambahan. Semua percobaan dibandingkan dengan panel ini.",
     "t6_02_learning_curve.png"),
    ("B. Percobaan 1: lag dan rolling",
     "Menambah PM2.5 beberapa jam lalu dan rata-rata bergulirnya.",
     "x1_02_learning_curve_lag_rolling.png"),
    ("C. Percobaan 2: siklik dan kalender",
     "Menambah pola jam, hari, dan bulan.",
     "x2_02_learning_curve_siklik_kalender.png"),
    ("D. Percobaan 3: TEMP dikurangi DEWP",
     "Menambah ukuran kelembapan udara (suhu dikurangi titik embun).",
     "xd_02_learning_curve_temp_dewp.png"),
    ("E. Percobaan 4: interaksi musim",
     "Membuat model berperilaku beda di tiap musim.",
     "x_musim_02_learning_curve.png"),
    ("F. Percobaan 5: stasiun tetangga",
     "Memakai PM2.5 stasiun lain sebagai fitur.",
     "xn_02_learning_curve_tetangga.png"),
    ("G. Percobaan 6A: gradient boosting",
     "Pohon keputusan yang dibangun bertahap, lebih lentur daripada Ridge.",
     "gb_01_learning_curve_lgbm_vs_ridge_rf.png"),
    ("H. Percobaan 6B: jaringan saraf",
     "Model berlapis (MLP, GRU, TCN) yang belajar pola sendiri.",
     "x6b_03_learning_curve_nn.png"),
    ("I. Percobaan 6C: target, bobot, loss",
     "Mengubah cara model belajar: bentuk target, bobot contoh, ukuran galat.",
     "x6c_02_learning_curve_bobot_dan_stasiun.png"),
    ("J. Percobaan 6D: diagnosis per horizon",
     "Kemampuan model untuk tiap jam ke depan (1 sampai 48 jam), bukan upaya perbaikan.",
     "x6d_02_learning_curve_per_horizon.png"),
    ("K. Percobaan 6D: batas atas bila cuaca t+24 diketahui",
     "BOCOR secara desain (cuaca jam target belum ada saat prediksi). Hanya alat ukur, bukan kinerja model.",
     "x6d_03_batas_atas_cuaca.png"),
    ("L. Percobaan 6E: ensemble",
     "Rata-rata beberapa model (misalnya Ridge dan random forest).",
     "x6e_02_learning_curve_model_ensemble.png"),
]
CARA = (
    "Cara membaca kurva\n"
    "• Sumbu x: persen data latih (yang terbaru) yang dipakai. Sumbu y: RMSE, yaitu galat\n"
    "   prediksi PM2.5 dalam µg/m³ (makin rendah makin baik).\n"
    "• Garis putus-putus: galat pada data latih. Garis tegas: galat pada data validasi\n"
    "   (data yang tidak dipakai belajar). Pita: sd antar fold.\n"
    "• Garis naive: tebakan sederhana tanpa belajar (RMSE 86,82).\n"
    "• S0 (panel A) adalah acuan. Kurva percobaan lain yang tidak lebih rendah dari S0\n"
    "   berarti tidak ada perbaikan.\n"
    "• Celah lebar antara garis latih dan validasi berarti model menghafal data latih\n"
    "   (overfitting)."
)
W = 13.0
imgs = [mpimg.imread(os.path.join(D, f)) for _, _, f in PANEL]
IMH = [W * im.shape[0] / im.shape[1] for im in imgs]
HEAD, TIT = 4.5, 1.0
H = HEAD + sum(h + TIT for h in IMH) + 0.3
fig = plt.figure(figsize=(W + 0.6, H), dpi=130)
def pos(top, h):  # top, h dalam inci dari atas
    return [0.3 / (W + 0.6), 1 - (top + h) / H, W / (W + 0.6), h / H]
axh = fig.add_axes(pos(0.1, HEAD - 0.2)); axh.axis("off")
axh.text(0.01, 0.97, CARA, fontsize=15, va="top", ha="left", linespacing=1.5, transform=axh.transAxes,
         bbox=dict(boxstyle="round,pad=0.5", fc="#f4f4f2", ec="#bbbbbb"))
y = HEAD
for (judul, definisi, f), im, h in zip(PANEL, imgs, IMH):
    fig.text(0.3 / (W + 0.6), 1 - (y + 0.38) / H, judul, fontsize=20, fontweight="bold", va="center")
    fig.text(0.3 / (W + 0.6), 1 - (y + 0.78) / H, definisi, fontsize=14.5, va="center", color="#333333")
    ax = fig.add_axes(pos(y + TIT, h)); ax.imshow(im); ax.axis("off")
    y += TIT + h
fig.savefig(os.path.join(D, "x_kurva_gabungan_percobaan.png"), dpi=130, facecolor="white")
