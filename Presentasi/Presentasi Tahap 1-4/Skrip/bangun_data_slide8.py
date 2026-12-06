"""Menyusun data slide 8 (Tahap 6) dari tabel hasil eksekusi notebook, tanpa menghitung ulang model.

Sumber (semua di Hasil/Tabel):
  t6_tabel_learning_curve.csv, t6_tabel_learning_curve_per_fold.csv, t6_tabel_percobaan_underestimasi.csv,
  t7_tabel_hasil_uji_kelompok.csv, t7_tabel_hasil_uji_stasiun.csv, t7_tabel_hasil_uji_sd_stasiun.csv, log_pembukaan_data_uji.csv,
  t7_prediksi_uji.csv (hanya untuk menghitung kejadian di atas 250 pada data uji yang sudah dibuka sekali).
  Langkah 6 (upaya mengatasi underfitting, validasi saja): x1_, x2_, x_musim_, xn_ (tabel learning curve dan ringkas),
  gb_tabel_learning_curve_per_fold.csv, x6b_learning_curve.csv, x6c_tabel_learning_curve_per_fold.csv, x6e_tabel_learning_curve.csv,
  x6e_tabel_model_ringkas.csv.
Skrip ini tidak membaca fitur_uji.csv sehingga tidak membuka data uji lagi.

Cara menjalankan dari akar repositori:
    python -I "Presentasi/Presentasi Tahap 1-4/Skrip/bangun_data_slide8.py"
Keluaran: Skrip/data_slide8.json, lalu blok D8 di SLIDE8.html diganti dengan isinya.
"""
import json
import pathlib
import re

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
AKAR = HERE.parents[2]
T = AKAR / "Hasil" / "Tabel"
RF_N, RI_N = "Random forest (leaf=200, mf=0.33)", "Ridge (alpha=1000)"

lc = pd.read_csv(T / "t6_tabel_learning_curve.csv", header=[0, 1], index_col=[0, 1])
pf = pd.read_csv(T / "t6_tabel_learning_curve_per_fold.csv")
out = {"lc": {}, "lc_cek": {}}
for key, nm in (("ridge", RI_N), ("rf", RF_N)):
    sub = lc.loc[nm]
    out["lc"][key] = {
        "frak": [float(i) for i in sub.index],
        "latih": [round(float(v), 2) for v in sub[("RMSE latih", "mean")]],
        "latih_sd": [round(float(v), 2) for v in sub[("RMSE latih", "std")]],
        "val": [round(float(v), 2) for v in sub[("RMSE validasi", "mean")]],
        "val_sd": [round(float(v), 2) for v in sub[("RMSE validasi", "std")]],
    }
    p = pf[pf["Model"] == nm]
    a = p[p["fraksi"] == 0.5].sort_values("fold")["RMSE validasi"].to_numpy()
    b = p[p["fraksi"] == 1.0].sort_values("fold")["RMSE validasi"].to_numpy()
    d = a - b
    v100 = out["lc"][key]["val"][-1]
    t100 = out["lc"][key]["latih"][-1]
    out["lc_cek"][key] = {
        "turun_50_ke_100": round(float(d.mean()), 2),
        "sd_selisih_berpasangan": round(float(d.std(ddof=1)), 2),
        "selisih_relatif": round((v100 - t100) / v100, 3),
        "selisih_latih_val": round(v100 - t100, 2),
    }

k = pd.read_csv(T / "t7_tabel_hasil_uji_kelompok.csv")
out["uji"] = {}
for g in ("semua", "stasiun_latih", "stasiun_uji"):
    s = k[k["kelompok"] == g].set_index("model")
    out["uji"][g] = {
        "baris": int(s["baris"].iloc[0]),
        # Catatan: CSV hanya 3 desimal (73.665, 54.825), sehingga round() di sini memberi 73.67 dan 54.83.
        # Nilai di data_slide8.json disamakan dengan keluaran notebook 6.3 (presisi penuh): 73.66 dan 54.82.
        "naive": [round(float(s.loc["Naive forecast", c]), 2) for c in ("RMSE", "MAE")],
        "ridge": [round(float(s.loc["Ridge (model final)", c]), 2) for c in ("RMSE", "MAE")],
        "rf": [round(float(s.loc["Random forest (pembanding)", c]), 2) for c in ("RMSE", "MAE")],
        "gain_ridge": round(float(s.loc["Ridge (model final)", "Perbaikan RMSE vs naive (%)"]), 1),
        "gain_rf": round(float(s.loc["Random forest (pembanding)", "Perbaikan RMSE vs naive (%)"]), 1),
    }

# Penyamaan dengan keluaran notebook 6.3 (presisi penuh): CSV 3 desimal membulat 73.665 ke 73.67 dan 54.825 ke 54.83.
assert out["uji"]["stasiun_latih"]["ridge"][0] == 73.67 and out["uji"]["stasiun_uji"]["naive"][1] == 54.83
out["uji"]["stasiun_latih"]["ridge"][0] = 73.66
out["uji"]["stasiun_uji"]["naive"][1] = 54.82

st = pd.read_csv(T / "t7_tabel_hasil_uji_stasiun.csv")
st["gain"] = (1 - st["RMSE ridge"] / st["RMSE naive"]) * 100
st["uji"] = st["kelompok_uji"] == "stasiun_uji"
st = st.sort_values(["uji", "RMSE ridge"])
out["stasiun"] = [
    {"n": r["stasiun"], "uji": bool(r["uji"]), "naive": round(float(r["RMSE naive"]), 2),
     "ridge": round(float(r["RMSE ridge"]), 2), "rf": round(float(r["RMSE rf"]), 2), "gain": round(float(r["gain"]), 1)}
    for r in st.to_dict("records")
]
out["stasiun_menang"] = int((st["RMSE ridge"] < st["RMSE naive"]).sum())

# Selisih RF dikurangi Ridge per stasiun (negatif = RF lebih kecil galatnya)
dr = (st["RMSE rf"] - st["RMSE ridge"]).to_numpy()
dm = (st["MAE rf"] - st["MAE ridge"]).to_numpy()
out["rf_vs_ridge"] = {
    "stasiun": [{"n": n, "uji": bool(u), "d_rmse": round(float(a), 3), "d_mae": round(float(b), 3)}
                for n, u, a, b in zip(st["stasiun"], st["uji"], dr, dm)],
    "rmse_rf_lebih_kecil": int((dr < 0).sum()),
    "mae_rf_lebih_kecil": int((dm < 0).sum()),
    "jumlah": int(len(st)),
    "mean_d_rmse": round(float(dr.mean()), 3), "sd_d_rmse": round(float(dr.std(ddof=1)), 3),
    "mean_d_mae": round(float(dm.mean()), 3), "sd_d_mae": round(float(dm.std(ddof=1)), 3),
}

sd = pd.read_csv(T / "t7_tabel_hasil_uji_sd_stasiun.csv").set_index("kelompok").loc["semua"]
out["sd_stasiun"] = {"ridge_rmse": round(float(sd["RMSE ridge sd"]), 2), "jumlah": int(sd["jumlah stasiun"])}

u = pd.read_csv(T / "t6_tabel_percobaan_underestimasi.csv")
out["under"] = [
    {"k": r["Model"].split(" ")[0], "nama": r["Model"], "rmse": round(float(r["RMSE rata-rata"]), 2),
     "recall150": round(float(r["Recall >150"]), 3), "alarm": round(float(r["Alarm palsu (proporsi)"]), 3)}
    for _, r in u.iterrows()
]

d = pd.read_csv(T / "t7_prediksi_uji.csv")
a = d["aktual"]
t250 = a > 250
out["tinggi"] = {
    "n_aktual_250": int(t250.sum()),
    "n_ridge_250": int((d["ridge"] > 250).sum()),
    "rata_aktual": round(float(a[t250].mean())),
    "rata_ridge": round(float(d.loc[t250, "ridge"].mean())),
    "n_jam": int(len(d)),
}

# ───────── Langkah 6: upaya mengatasi underfitting (validasi 5 fold saja; tidak ada data uji) ─────────
FR = [0.1, 0.25, 0.5, 0.75, 1.0]
S0V = out["lc"]["ridge"]["val"]  # kurva validasi Ridge acuan (sama dengan Gambar 24)
S0_100 = float(pd.read_csv(T / "x1_tabel_lag_rolling_ringkas.csv").query("Himpunan.str.startswith('S0') and Model == 'Ridge alpha=1000 (beku)'", engine="python")["RMSE"].iloc[0])


def r2(a):
    return [round(float(v), 2) for v in a]


def kurva_gabung(berkas, himpunan, model="Ridge"):
    """Kurva belajar (rata-rata 5 fold): validasi, sd validasi, dan latih."""
    t = pd.read_csv(T / berkas, header=[0, 1], index_col=[0, 1, 2])
    sub = t.xs(himpunan, level=1).xs(model, level=0)
    assert [float(i) for i in sub.index] == FR
    return {"kurva": r2(sub[("RMSE validasi", "mean")]), "val_sd": r2(sub[("RMSE validasi", "std")]), "latih": r2(sub[("RMSE latih", "mean")])}


def kurva_fold(df, kol_latih, kol_val):
    """Sama seperti kurva_gabung, dari tabel per fold (rata-rata dan sd antar fold, ddof=1)."""
    g = df.groupby("fraksi")
    assert [float(i) for i in g.size().index] == FR
    return {"kurva": r2(g[kol_val].mean()), "val_sd": r2(g[kol_val].std()), "latih": r2(g[kol_latih].mean())}


def baris_ringkas(berkas, himpunan, model="Ridge alpha=1000 (beku)"):
    r = pd.read_csv(T / berkas)
    r = r[(r["Himpunan"] == himpunan) & (r["Model"] == model)].iloc[0]
    return {"rmse": round(float(r["RMSE"]), 2), "delta": round(float(r["Penurunan RMSE vs S0"]), 2),
            "sd_sel": round(float(r["sd selisih"]), 2), "fold_baik": int(str(r["Fold lebih baik"]).split(" ")[0])}


def dari_fold(ref, cand):
    """ref dan cand: RMSE validasi per fold (Ridge acuan dan upaya), selisih = ref - cand (positif = membaik)."""
    d = np.asarray(ref) - np.asarray(cand)
    return {"rmse": round(float(np.mean(cand)), 2), "delta": round(float(d.mean()), 2),
            "sd_sel": round(float(d.std(ddof=1)), 2), "fold_baik": int((d > 0).sum())}


up = []
H = "S1 F1 + PM2.5 sd dan riwayat panjang (G1,G2)"
up.append({"k": "lag", "nama": "Fitur lag dan rolling PM2.5", "varian": "S1", **kurva_gabung("x1_tabel_learning_curve.csv", H),
           **baris_ringkas("x1_tabel_lag_rolling_ringkas.csv", H)})
H = "K1 F1 + siklik tambahan (8)"
up.append({"k": "siklik", "nama": "Fitur siklik dan kalender", "varian": "K1", **kurva_gabung("x2_tabel_learning_curve.csv", H),
           **baris_ringkas("x2_tabel_siklik_kalender_ringkas.csv", H)})
H = "M3 M1 + musim x TEMP, WSPM"
up.append({"k": "musim", "nama": "Interaksi musim", "varian": "M3", **kurva_gabung("x_musim_tabel_learning_curve.csv", H),
           **baris_ringkas("x_musim_tabel_ringkas.csv", H, "Ridge")})
H = "N1 F1 + rata-rata 8 tetangga"
up.append({"k": "tetangga", "nama": "PM2.5 stasiun tetangga", "varian": "N1", **kurva_gabung("xn_tabel_learning_curve.csv", H),
           **baris_ringkas("xn_tabel_tetangga_ringkas.csv", H)})

g = pd.read_csv(T / "gb_tabel_learning_curve_per_fold.csv")
gr = g[(g["model"] == RI_N) & (g["fraksi"] == 1.0)].sort_values("fold")["RMSE validasi"].to_numpy()
gl = g[(g["model"] == "LightGBM terpilih") & (g["fraksi"] == 1.0)].sort_values("fold")["RMSE validasi"].to_numpy()
up.append({"k": "boosting", "nama": "Gradient boosting (LightGBM)", "varian": "LightGBM", **kurva_fold(g[g["model"] == "LightGBM terpilih"], "RMSE latih", "RMSE validasi"),
           **dari_fold(gr, gl)})

n = pd.read_csv(T / "x6b_learning_curve.csv")
NM = "MLP multi-horizon (16) wd=1 p=0.3 (rata-rata 3 seed)"
n1 = n[n["fraksi"] == 1.0]
nr = n1[n1["model"] == RI_N].sort_values("fold")["rmse_valid"].to_numpy()
nm_ = n1[n1["model"] == NM].sort_values("fold")["rmse_valid"].to_numpy()
up.append({"k": "saraf", "nama": "Jaringan saraf (MLP, horizon bantu)", "varian": "MH-MLP", **kurva_fold(n[n["model"] == NM], "rmse_latih", "rmse_valid"),
           **dari_fold(nr, nm_)})

c = pd.read_csv(T / "x6c_tabel_learning_curve_per_fold.csv")
c = c[(c["model"] == "Ridge") & (c["fraksi"] == 1.0)]
cr = c[c["teknik"] == "S0 acuan"].sort_values("fold")["RMSE_validasi"].to_numpy()
C3 = "c3 bobot 1/(PM2.5(t)+median)"
cc = c[c["teknik"] == C3].sort_values("fold")["RMSE_validasi"].to_numpy()
cfull = pd.read_csv(T / "x6c_tabel_learning_curve_per_fold.csv")
cfull = cfull[(cfull["model"] == "Ridge") & (cfull["teknik"] == C3)]
up.append({"k": "bobot", "nama": "Bobot sampel 1/(PM2.5 + median)", "varian": "c3", **kurva_fold(cfull, "RMSE_latih", "RMSE_validasi"),
           **dari_fold(cr, cc)})

E1 = "E1 rata-rata Ridge+RF"
el = pd.read_csv(T / "x6e_tabel_learning_curve.csv", header=[0, 1], index_col=[0, 1]).loc[E1]
em = pd.read_csv(T / "x6e_tabel_model_ringkas.csv").set_index("Model")
e = em.loc[E1]
e2 = em.loc["E2 rata-rata Ridge+RF+MLP (alpha=30)"]
up.append({"k": "ensemble", "nama": "Rata-rata Ridge dan random forest", "varian": "E1", "kurva": r2(el[("RMSE validasi", "mean")]), "val_sd": r2(el[("RMSE validasi", "std")]), "latih": r2(el[("RMSE latih", "mean")]),
           "rmse": round(float(e["RMSE validasi"]), 2), "delta": round(float(e["Selisih vs Ridge"]), 2), "sd_sel": round(float(e["sd selisih"]), 2),
           "fold_baik": int(e["Fold lebih baik dari Ridge"])})
for u_ in up:
    assert len(u_["kurva"]) == len(u_["latih"]) == len(u_["val_sd"]) == 5, u_["k"]
    assert abs(u_["kurva"][-1] - u_["rmse"]) < 0.015, (u_["k"], u_["kurva"][-1], u_["rmse"])
up.sort(key=lambda u_: -u_["delta"])
out["upaya"] = {"acuan_kurva": S0V, "acuan_latih": out["lc"]["ridge"]["latih"], "acuan_val_sd": out["lc"]["ridge"]["val_sd"], "acuan_rmse": round(S0_100, 2), "sd_fold": out["lc"]["ridge"]["val_sd"][-1],
                "e2_delta": round(float(e2["Selisih vs Ridge"]), 2), "daftar": up}

lg = pd.read_csv(T / "log_pembukaan_data_uji.csv")
assert len(lg) == 2 and lg["sha256_berkas"].nunique() == 1, "log harus berisi pembukaan evaluasi final dan satu pengecualian Tahap 7 pada berkas yang sama"
lg = lg.iloc[[0]]  # slide memakai pembukaan pertama (evaluasi final)
out["log"] = {"waktu": lg["waktu"].iloc[0], "sha": lg["sha256_berkas"].iloc[0][:12],
              "commit": re.search(r"commit konfigurasi (\w+)", lg["alasan"].iloc[0]).group(1)[:7],
              "berkas": lg["berkas"].iloc[0]}

(HERE / "data_slide8.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
html = HERE.parent / "SLIDE8.html"
if html.exists():
    s = html.read_text(encoding="utf-8")
    blok = "/*D8*/" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "/*D8END*/"
    s2, n = re.subn(r"/\*D8\*/.*?/\*D8END\*/", lambda m: blok, s, flags=re.S)
    assert n == 1
    html.write_text(s2, encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
