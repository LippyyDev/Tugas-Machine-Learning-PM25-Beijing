"""Menghitung data visual slide 6 (Model lanjutan).

Aturan:
- Hanya data latih: Data/Data Olahan/fitur_latih.csv (9 stasiun latih, target sebelum BATAS 2016-05-12 19:00).
  fitur_uji.csv tidak dibuka.
- Gambar 18 (korelasi fitur riwayat PM2.5 dan peta interaksi angin x titik embun) dan Gambar 19
  (garis linear dan pohon pada satu fitur, titik embun) bersifat deskriptif atau ilustrasi pada data latih,
  bukan skor validasi model. RMSE di Gambar 19 dihitung pada data yang sama dengan yang dipakai untuk
  menyesuaikan garis (dalam sampel), jadi hanya menunjukkan bentuk, bukan kemampuan meramal.
- Gambar 20 sampai 22 memakai tabel hasil notebook: t5_tabel_tuning_ridge.csv dan t5_tabel_tuning_rf.csv.

Cara menjalankan dari akar repositori:
    python -I "Presentasi/Presentasi Tahap 1-4/Skrip/bangun_data_slide6.py"
Keluaran: Presentasi/Presentasi Tahap 1-4/Skrip/data_slide6.json
"""
import json
import pathlib

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor

AKAR = pathlib.Path(__file__).resolve().parents[3]
BATAS = pd.Timestamp("2016-05-12 19:00")
KELUAR = pathlib.Path(__file__).resolve().parent / "data_slide6.json"

d = pd.read_csv(AKAR / "Data" / "Data Olahan" / "fitur_latih.csv", parse_dates=["waktu"])
assert d["waktu"].max() < BATAS and d["stasiun"].nunique() == 9

# Gambar 18 kiri: korelasi antar fitur riwayat PM2.5
LAG = ["PM2.5", "PM2.5_lag1", "PM2.5_lag2", "PM2.5_lag3", "PM2.5_lag6", "PM2.5_lag12", "PM2.5_lag24", "PM2.5_lag48",
       "PM2.5_rata6j", "PM2.5_rata24j", "PM2.5_rata72j"]
C = d[LAG].corr()
off = C.values[np.triu_indices(len(LAG), 1)]

# Gambar 18 kiri (animasi): sampel acak 350 baris, PM2.5 1 jam lalu dan 2 jam lalu (sampel tetap, seed 7)
sm = d.dropna(subset=["PM2.5_lag1", "PM2.5_lag2"])
slope, icpt = np.polyfit(sm["PM2.5_lag1"], sm["PM2.5_lag2"], 1)
samp = sm[(sm["PM2.5_lag1"] <= 300) & (sm["PM2.5_lag2"] <= 300)].sample(350, random_state=7)

# Gambar 18 kanan: rata-rata target menurut kelompok kecepatan angin x titik embun
x = d.dropna(subset=["target", "WSPM", "DEWP"])
w = pd.cut(x["WSPM"], [0, 1, 2, 4, 100], labels=["0-1", "1-2", "2-4", ">4"])
e = pd.cut(x["DEWP"], [-100, -15, -5, 5, 15, 100], labels=["<-15", "-15..-5", "-5..5", "5..15", ">15"])
P = x.pivot_table(index=w, columns=e, values="target", aggfunc="mean", observed=True)
N = x.pivot_table(index=w, columns=e, values="target", aggfunc="count", observed=True)

# Gambar 19: rata-rata target per kelompok titik embun, garis linear, pohon kecil (semuanya pada fitur DEWP saja)
bins = list(range(-35, 31, 5))
x2 = x.assign(b=pd.cut(x["DEWP"], bins, right=False))
g = x2.groupby("b", observed=True)["target"].agg(["mean", "count"])
X, y = x[["DEWP"]].values, x["target"].values
lin = LinearRegression().fit(X, y)
tree = DecisionTreeRegressor(max_leaf_nodes=6, min_samples_leaf=2000, random_state=0).fit(X, y)
gx = np.arange(-35, 31, 1.0).reshape(-1, 1)
rm = lambda p: float(np.sqrt(np.mean((y - p) ** 2)))

# Gambar 20 sampai 22: tabel tuning
T = AKAR / "Hasil" / "Tabel"
tr = pd.read_csv(T / "t5_tabel_tuning_ridge.csv")
trf = pd.read_csv(T / "t5_tabel_tuning_rf.csv")
naive = pd.read_csv(T / "t4_tabel_baseline.csv")

out = {
    "lag_label": ["PM2.5 t", "lag 1", "lag 2", "lag 3", "lag 6", "lag 12", "lag 24", "lag 48", "rata 6j", "rata 24j", "rata 72j"],
    "korelasi": C.round(3).values.tolist(),
    "korelasi_maks_luar_diagonal": float(off.max().round(3)),
    "korelasi_rata_luar_diagonal": float(off.mean().round(3)),
    "sebar": samp[["PM2.5_lag1", "PM2.5_lag2"]].round(0).values.tolist(), "garis_lag": [round(float(slope), 4), round(float(icpt), 2)],
    "r_lag12": round(float(sm["PM2.5_lag1"].corr(sm["PM2.5_lag2"])), 3),
    "n_baris_latih": int(len(d)),
    "angin": list(P.index.astype(str)), "embun": list(P.columns.astype(str)),
    "peta": P.round(1).values.tolist(), "peta_n": N.values.tolist(),
    "embun_x": [float(i.left + 2.5) for i in g.index], "embun_rata": g["mean"].round(1).tolist(), "embun_n": g["count"].tolist(),
    "garis_x": gx[:, 0].tolist(), "garis_linear": lin.predict(gx).round(1).tolist(), "garis_pohon": tree.predict(gx).round(1).tolist(),
    "rmse_linear": round(rm(lin.predict(X)), 2), "rmse_pohon": round(rm(tree.predict(X)), 2), "sd_target": round(float(y.std()), 2),
    "ridge": [{"alpha": float(a), "rmse": float(r)} for a, r in zip(tr["alpha"], tr["RMSE rata-rata"])],
    "rf": [{"leaf": int(a), "mf": float(b), "rmse": float(r)} for a, b, r in zip(trf["min_samples_leaf"], trf["max_features"], trf["RMSE rata-rata"])],
}
KELUAR.write_text(json.dumps(out, ensure_ascii=False))
print('r lag1 lag2', out['r_lag12'], out['garis_lag'])
print("korelasi maks/rata:", out["korelasi_maks_luar_diagonal"], out["korelasi_rata_luar_diagonal"])
print("RMSE dalam sampel linear/pohon/sd:", out["rmse_linear"], out["rmse_pohon"], out["sd_target"])
print(pd.DataFrame(out["peta"], index=out["angin"], columns=out["embun"]).to_string())
print(pd.DataFrame(out["peta_n"], index=out["angin"], columns=out["embun"]).to_string())
print(list(zip(out["embun_x"], out["embun_rata"], out["embun_n"])))
print(out["ridge"], out["rf"])
print(naive.head(3).to_string())
