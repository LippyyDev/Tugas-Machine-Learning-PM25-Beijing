#!/usr/bin/env python3
"""Gambar ulang empat diagram Laporan Akhir khusus untuk DOCX (lebar satu kolom IEEE, 3,38 inci).

Angka tidak berubah dari gambar asli di Hasil/Gambar/:
  docx_01  = t2_02_pembagian_data       : jumlah baris dari keluaran sel 15 notebook utama
  docx_02  = t3_01_fold_validasi        : batas fold direkonstruksi dari TimeSeriesSplit(n_splits=5, gap=24) pada
                                          28.027 jam, lalu dicocokkan dengan keluaran sel 32 notebook (assert)
  docx_03  = t6_02_learning_curve       : dihitung dari Hasil/Tabel/gb_tabel_learning_curve_per_fold.csv
                                          (Ridge dan random forest, 5 fold x 5 fraksi), acuan naive dari t4_tabel_baseline.csv
  docx_04  = t7_03_rmse_menurut_rentang : RMSE dan jumlah baris dari keluaran sel 73 notebook utama (1 desimal).
                                          Berkas prediksi uji tidak dibuka lagi.
Pemakaian: docx_gambar.py <repo_dir> <out_dir> [dpi]
"""
import os, sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Rectangle, Patch

REPO, OUT = sys.argv[1], sys.argv[2]
DPI = int(sys.argv[3]) if len(sys.argv) > 3 else 450
os.makedirs(OUT, exist_ok=True)

BIRU, ORANYE, ABU = "#2a78d6", "#eb6834", "#b4b2a9"      # sama dengan gambar asli
ABU_MUDA, TEKS_KET = "#d9d7d0", "#52514e"
W = 3.38                                                 # lebar satu kolom templat IEEE A4 (inci)
plt.rcParams.update({
    "font.family": "Inter", "font.size": 7, "axes.titlesize": 7, "axes.labelsize": 7,
    "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "legend.fontsize": 6.5,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.5,
    "axes.grid": True, "grid.alpha": 0.3, "grid.linewidth": 0.4,
    "xtick.major.size": 2, "ytick.major.size": 2, "xtick.major.width": 0.5, "ytick.major.width": 0.5,
    "lines.linewidth": 1.0, "lines.markersize": 3, "figure.dpi": 100,
})

def angka(x):
    return f"{x:,.0f}".replace(",", ".")       # 35064 menjadi 35.064, seperti gambar asli

def simpan(fig, nama):
    fig.savefig(os.path.join(OUT, nama), dpi=DPI)
    plt.close(fig)
    print("tulis", nama)

# ------------------------------------------------------------------ Gambar 1: pembagian data
def gambar1():
    n_blok = [252459, 63117, 84153, 21039]           # latih, uji (9 stasiun), tidak dipakai, uji (3 stasiun)
    total = sum(n_blok)
    assert total == 420768
    n_latih, n_uji = 9, 3
    tinggi_latih = n_latih / 12
    lebar_awal = 0.8
    sel = [(0.0, 1 - tinggi_latih, lebar_awal, tinggi_latih, "LATIH", n_blok[0], BIRU, "white"),
           (lebar_awal, 1 - tinggi_latih, 1 - lebar_awal, tinggi_latih, "UJI", n_blok[1], ORANYE, "#0b0b0b"),
           (0.0, 0.0, lebar_awal, 1 - tinggi_latih, "TIDAK DIPAKAI", n_blok[2], ABU_MUDA, "#0b0b0b"),
           (lebar_awal, 0.0, 1 - lebar_awal, 1 - tinggi_latih, "UJI", n_blok[3], ORANYE, "#0b0b0b")]
    fig, ax = plt.subplots(figsize=(W, 2.95))
    for kiri, bawah, lebar, tinggi, peran, n, warna, teks in sel:
        ax.add_patch(Rectangle((kiri + 0.004, bawah + 0.006), lebar - 0.008, tinggi - 0.012, color=warna))
        if peran == "UJI":
            isi = f"{peran}\n{angka(n)}\nbaris\n({n / total:.0%})"
        else:
            isi = f"{peran}\n{angka(n)} baris\n({n / total:.0%})"
        ax.text(kiri + lebar / 2, bawah + tinggi / 2, isi, ha="center", va="center", fontsize=7, color=teks,
                fontweight="bold" if peran != "TIDAK DIPAKAI" else "normal", linespacing=1.15)
    ax.text(-0.015, 1 - tinggi_latih / 2, f"{n_latih} stasiun\nlatih", ha="right", va="center", fontsize=7)
    ax.text(-0.015, (1 - tinggi_latih) / 2, f"{n_uji} stasiun\nuji", ha="right", va="center", fontsize=7)
    ax.text(lebar_awal / 2, 1.02, "80% waktu awal (sebelum 2016-05-12 19:00)", ha="center", fontsize=6.5)
    ax.text(lebar_awal + (1 - lebar_awal) / 2, 1.02, "20% waktu\nakhir", ha="center", fontsize=6.5, linespacing=1.1)
    ax.set(xlim=(-0.2, 1), ylim=(0, 1.12))
    ax.axis("off")
    fig.text(0.01, 0.99, "Luas kotak sebanding dengan jumlah baris. Hanya waktu dan\n"
             "jumlah baris yang dipakai, nilai PM2.5 data uji tidak dibuka.", fontsize=6.5, color=TEKS_KET, va="top", linespacing=1.2)
    fig.subplots_adjust(left=0.01, right=0.995, top=0.855, bottom=0.01)
    simpan(fig, "docx_01_pembagian_data.png")

# ------------------------------------------------------------------ Gambar 2: fold validasi
def gambar2():
    t0 = pd.Timestamp("2013-03-01 00:00")
    n = 28027                                         # jam unik latih dengan target t+24 masih di periode latih
    cv_test = n // 6                                  # TimeSeriesSplit(n_splits=5): ukuran validasi = n // (5 + 1)
    assert cv_test == 4671
    starts = range(n - 5 * cv_test, n, cv_test)
    folds = []
    for s in starts:
        a0, a1 = t0, t0 + pd.Timedelta(hours=s - 24 - 1)        # latih: [0, s - gap)
        b0, b1 = t0 + pd.Timedelta(hours=s), t0 + pd.Timedelta(hours=s + cv_test - 1)
        folds.append(((a0, a1), (b0, b1), s - 24))
    # cocokkan dengan keluaran sel 32 notebook (tanggal batas dan jumlah jam)
    cek = [("2013-09-10", "2013-09-11", "2014-03-25", 4648), ("2014-03-24", "2014-03-25", "2014-10-05", 9319),
           ("2014-10-04", "2014-10-05", "2015-04-18", 13990), ("2015-04-17", "2015-04-18", "2015-10-30", 18661),
           ("2015-10-29", "2015-10-30", "2016-05-11", 23332)]
    for (a, b, n_lat), (la, vb0, vb1, nj) in zip(folds, cek):
        assert f"{a[1]:%Y-%m-%d}" == la and f"{b[0]:%Y-%m-%d}" == vb0 and f"{b[1]:%Y-%m-%d}" == vb1 and n_lat == nj, (a, b)
    batas = pd.Timestamp("2016-05-12 19:00")
    akhir = pd.Timestamp("2017-02-28 23:00")          # jam terakhir data (420.768 / 12 stasiun = 35.064 jam)
    assert t0 + pd.Timedelta(hours=35064 - 1) == akhir
    fig, ax = plt.subplots(figsize=(W, 2.2))
    t = mdates.date2num
    for i, (a, b, _) in enumerate(folds):
        ax.barh(i, t(a[1]) - t(a[0]), left=t(a[0]), color=BIRU, height=0.6)
        ax.barh(i, t(b[1]) - t(b[0]), left=t(b[0]), color=ORANYE, height=0.6)
    ax.barh(len(folds), t(akhir) - t(batas), left=t(batas), color=ABU, height=0.6)
    ax.set_yticks(range(len(folds) + 1), [f"Fold {i}" for i in range(1, len(folds) + 1)] + ["Data uji"])
    ax.invert_yaxis()
    ax.xaxis_date()
    ax.xaxis.set_major_locator(mdates.YearLocator(base=1, month=1, day=1))
    ax.xaxis.set_minor_locator(mdates.MonthLocator(bymonth=7))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    ax.set_xlim(t(pd.Timestamp("2013-03-01")), t(pd.Timestamp("2017-03-31")))
    ax.set(xlabel="Waktu")
    ax.grid(axis="y", visible=False)
    fig.legend(handles=[Patch(color=BIRU, label="Latih"), Patch(color=ORANYE, label="Validasi"),
                        Patch(color=ABU, label="Data uji (disimpan)")], loc="upper right", frameon=False, ncol=3,
               bbox_to_anchor=(0.995, 0.855), handlelength=1.2, columnspacing=1.0, handletextpad=0.5)
    fig.text(0.01, 0.99, "Tiap baris satu fold. Ada gap 24 jam antara latih dan validasi\n"
             "(terlalu sempit untuk terlihat). Data uji tidak dipakai.", fontsize=6.5, color=TEKS_KET, va="top", linespacing=1.2)
    fig.subplots_adjust(left=0.15, right=0.985, top=0.75, bottom=0.17)
    simpan(fig, "docx_02_fold_validasi.png")

# ------------------------------------------------------------------ Gambar 3: learning curve
def gambar3():
    d = pd.read_csv(os.path.join(REPO, "Hasil", "Tabel", "gb_tabel_learning_curve_per_fold.csv"))
    naive = pd.read_csv(os.path.join(REPO, "Hasil", "Tabel", "t4_tabel_baseline.csv"), index_col=0).loc["Naive forecast", "RMSE rata-rata"]
    assert abs(naive - 86.82) < 1e-9
    modelku = [("Ridge (alpha=1000)", "Ridge\n(alpha=1000)"), ("Random forest (leaf=200, mf=0.33)", "Random forest\n(leaf=200, mf=0.33)")]
    fraksi = [0.1, 0.25, 0.5, 0.75, 1.0]
    fig, axs = plt.subplots(1, 2, figsize=(W, 2.3), sharey=True)
    for a, (nama, judul) in zip(axs, modelku):
        g = d[d["model"] == nama].groupby("fraksi")
        x = [int(round(f * 100)) for f in fraksi]
        for kolom, warna, lab in (("RMSE latih", ABU, "Latih"), ("RMSE validasi", BIRU, "Validasi")):
            mu, sd = g[kolom].mean().to_numpy(), g[kolom].std(ddof=1).to_numpy()
            a.plot(x, mu, marker="o", color=warna, label=lab)
            a.fill_between(x, mu - sd, mu + sd, color=warna, alpha=0.15, linewidth=0)
        a.axhline(naive, color=ORANYE, ls="--", lw=0.8, label="naive (validasi)")
        a.set_title(judul, fontsize=7, loc="left", linespacing=1.1)
        a.set_xticks(x)
        a.tick_params(axis="x", labelsize=6.5)
    axs[0].set_ylabel("RMSE (µg/m³)")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, loc="upper right", ncol=3, bbox_to_anchor=(0.995, 0.925), handlelength=1.6,
               columnspacing=1.0, handletextpad=0.5)
    fig.supxlabel("Persen data latih terbaru yang dipakai", fontsize=7, y=0.01)
    fig.text(0.01, 0.995, "Learning curve (rata-rata ± sd antar fold, validasi berurutan waktu)", fontsize=6.5,
             color=TEKS_KET, va="top")
    fig.subplots_adjust(left=0.135, right=0.99, top=0.70, bottom=0.19, wspace=0.08)
    simpan(fig, "docx_03_learning_curve.png")

# ------------------------------------------------------------------ Gambar 4: RMSE menurut rentang
def gambar4():
    rentang = ["<=35", "36-75", "76-115", "116-150", "151-250", ">250"]
    baris = [30994, 19530, 12471, 6157, 7892, 3660]
    rmse_naive = [90.8, 57.9, 59.9, 75.4, 108.9, 190.7]
    rmse_ridge = [65.0, 32.5, 30.2, 49.4, 89.2, 222.2]
    label_naive = ["91", "58", "60", "75", "109", "191"]          # sama dengan label gambar asli
    label_ridge = ["65", "32", "30", "49", "89", "222"]
    lebih = [r for r, a_, b_ in zip(rentang, rmse_ridge, rmse_naive) if a_ > b_]
    assert lebih == [">250"]
    fig, ax = plt.subplots(figsize=(W, 2.6))
    x = np.arange(len(rentang)); w = 0.4
    for j, (nilai, lab, nama, warna) in enumerate(((rmse_naive, label_naive, "Naive forecast", ABU),
                                                    (rmse_ridge, label_ridge, "Ridge (final)", BIRU))):
        pos = x + (j - 0.5) * w
        ax.bar(pos, nilai, w, color=warna, label=nama)
        for xi, v, l in zip(pos, nilai, lab):
            ax.text(xi, v, l, ha="center", va="bottom", fontsize=6)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{r}\n(n={angka(n)})" for r, n in zip(rentang, baris)], fontsize=6)
    ax.set_xlim(-0.6, len(rentang) - 0.4)
    ax.set_ylim(0, 255)
    ax.set_ylabel("RMSE (µg/m³)")
    ax.set_xlabel("Rentang PM2.5 aktual (µg/m³). Dikelompokkan menurut nilai\n"
                  "aktual, jadi galat ekstrem sebagian akibat cara\nmengelompokkan.", fontsize=6.5, linespacing=1.2)
    ax.legend(frameon=False, loc="upper left", handlelength=1.2, borderaxespad=0.1)
    ax.grid(axis="x", visible=False)
    fig.text(0.01, 0.99, "Ridge lebih rendah dari naive, kecuali di rentang >250", fontsize=6.5, color=TEKS_KET, va="top")
    fig.subplots_adjust(left=0.135, right=0.99, top=0.93, bottom=0.30)
    simpan(fig, "docx_04_rmse_menurut_rentang.png")

if __name__ == "__main__":
    gambar1(); gambar2(); gambar3(); gambar4()
