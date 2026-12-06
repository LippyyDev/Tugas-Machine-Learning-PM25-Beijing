"""Menyusun data slide 8 (Tahap 6) dari tabel hasil eksekusi notebook, tanpa menghitung ulang model.

Sumber (semua di Hasil/Tabel):
  t6_tabel_learning_curve.csv, t6_tabel_learning_curve_per_fold.csv, t6_tabel_percobaan_underestimasi.csv,
  t7_tabel_hasil_uji_kelompok.csv, t7_tabel_hasil_uji_stasiun.csv, t7_tabel_hasil_uji_sd_stasiun.csv, log_pembukaan_data_uji.csv,
  t7_prediksi_uji.csv (hanya untuk menghitung kejadian di atas 250 pada data uji yang sudah dibuka sekali).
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
