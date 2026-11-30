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
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.preprocessing import StandardScaler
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

# Gambar 18 kiri (versi akhir): koefisien Ridge pada 5 fitur riwayat yang berkorelasi erat, semua data latih,
# fitur dibakukan seperti di notebook (median lalu StandardScaler). Dilatih ulang untuk tiap alpha di grid tuning.
dd = d.dropna(subset=["target"])
KOL = [c for c in dd.columns if c not in ("waktu", "stasiun", "target")]
imp = SimpleImputer(strategy="median"); esk = StandardScaler()
Xs = esk.fit_transform(imp.fit_transform(dd[KOL]))
ys = dd["target"].values
FIT5 = ["PM2.5_lag1", "PM2.5_lag2", "PM2.5_lag3", "PM2.5_lag6", "PM2.5_rata6j"]
ix = [KOL.index(c) for c in FIT5]
koef = {"0": LinearRegression().fit(Xs, ys).coef_[ix].round(2).tolist()}
for a in [0.1, 1, 10, 100, 1000]:
    koef[str(a)] = Ridge(alpha=a).fit(Xs, ys).coef_[ix].round(2).tolist()
r5 = dd[FIT5].corr().values[np.triu_indices(5, 1)]

# Gambar 18 kanan (versi akhir): tebakan pohon-pohon Random Forest (konfigurasi terpilih) untuk SATU baris data latih.
# Baris ini ada di data latih model, jadi hanya untuk menunjukkan cara kerja, bukan akurasi.
rf = RandomForestRegressor(n_estimators=100, max_depth=None, max_samples=0.5, bootstrap=True, min_samples_leaf=200,
                           max_features=0.33, random_state=42, n_jobs=2).fit(Xs, ys)
baris = 234830
tebak = np.array([e.predict(Xs[baris:baris + 1])[0] for e in rf.estimators_])

# Studi kasus Gambar 18: satu baris data latih (Wanshouxigong, 17 Des 2014 19.00). Semua angka dari model yang dilatih pada data latih.
baris_d = dd.iloc[baris]
mentah = imp.transform(dd[KOL].iloc[[baris]])[0]
nilai = lambda c: float(mentah[KOL.index(c)])
rdg = Ridge(alpha=1000).fit(Xs, ys)
kontrib = rdg.coef_ * Xs[baris]
urut = np.argsort(-np.abs(kontrib))[:5]
NAMA = {"PRES": "tekanan udara", "NO2": "NO2", "O3": "O3", "DEWP": "titik embun", "bulan_cos": "musim (bulan)",
        "PM2.5": "PM2.5 jam ini", "PM2.5_lag1": "PM2.5 1 jam lalu", "PM2.5_lag2": "PM2.5 2 jam lalu", "CO": "CO", "SO2": "SO2",
        "PM10": "PM10", "WSPM": "angin", "PM2.5_rata6j": "rata-rata PM2.5 6 jam", "PM2.5_rata24j": "rata-rata PM2.5 24 jam"}
lain = float(rdg.predict(Xs[baris:baris + 1])[0] - rdg.intercept_ - kontrib[urut].sum())
jalur = []
for t in range(3):
    e = rf.estimators_[t]; tr = e.tree_
    node = e.decision_path(Xs[baris:baris + 1]).indices[:-1][:3]
    q = []
    for n in node:
        f = tr.feature[n]; thr = float(tr.threshold[n] * esk.scale_[f] + esk.mean_[f]); v = float(mentah[f])
        q.append({"fitur": NAMA.get(KOL[f], KOL[f]), "batas": round(thr, 1), "nilai": round(v, 1), "ya": bool(v <= thr)})
    jalur.append({"tanya": q, "tebakan": float(round(e.predict(Xs[baris:baris + 1])[0], 0))})
kasus = {
    "judul": str(baris_d["stasiun"]) + ", " + baris_d["waktu"].strftime("%d-%m-%Y %H.%M"), "aktual": float(baris_d["target"]),
    "fitur": [[NAMA[c], round(nilai(c), 1)] for c in ["PM2.5", "PM2.5_lag1", "PM2.5_lag2", "PM2.5_rata24j", "NO2", "PRES", "DEWP", "WSPM"]],
    "ridge_awal": float(round(rdg.intercept_, 1)),
    "ridge_langkah": [[NAMA[KOL[j]], float(round(kontrib[j], 1))] for j in urut] + [["fitur lain", float(round(lain, 1))]],
    "ridge_ramal": float(round(rdg.predict(Xs[baris:baris + 1])[0], 1)),
    "rf_jalur": jalur,
}


# Gambar 18 tahap 2 dan 3: contoh garis lurus pada 15 titik nyata (PM2.5 jam ini lawan PM2.5 24 jam ke depan),
# Ridge pada x terbaku. Nilai alpha dibuat besar relatif terhadap 15 titik supaya efek penalti terlihat;
# pada 246 ribu baris efeknya jauh lebih kecil.
cand = dd[(dd["PM2.5"] <= 250) & (dd["target"] <= 350)].dropna(subset=["PM2.5"])
t15 = cand.sample(15, random_state=11)
x15, y15 = t15["PM2.5"].values, t15["target"].values
mu, sdv = x15.mean(), x15.std()
alf = [0, 2, 5, 10, 20, 40]
gar = {"titik": np.c_[x15, y15].round(0).tolist(), "alpha": alf, "a": [], "b": []}
for a_ in alf:
    m_ = Ridge(alpha=a_).fit(((x15 - mu) / sdv).reshape(-1, 1), y15)
    b_ = m_.coef_[0] / sdv
    gar["b"].append(round(float(b_), 4)); gar["a"].append(round(float(m_.intercept_ - b_ * mu), 2))

# Gambar 18 kiri (versi lama, tidak dipakai lagi di slide): sebaran
sm = d.dropna(subset=["PM2.5_lag1", "PM2.5_lag2"])
# Gambar 18 kanan (versi lama): rata-rata target menurut kelompok kecepatan angin x titik embun
x = d.dropna(subset=["target", "WSPM", "DEWP"])
w = pd.cut(x["WSPM"], [0, 1, 2, 4, 100], labels=["0-1", "1-2", "2-4", ">4"])
e = pd.cut(x["DEWP"], [-100, -15, -5, 5, 15, 100], labels=["<-15", "-15..-5", "-5..5", "5..15", ">15"])
P = x.pivot_table(index=w, columns=e, values="target", aggfunc="mean", observed=True)
N = x.pivot_table(index=w, columns=e, values="target", aggfunc="count", observed=True)


# Gambar 19 (baru): efek angin dan titik embun hanya dijumlahkan (cara Ridge) lawan boleh berinteraksi (rata-rata per sel).
# Semua pada data latih, dalam sampel, ilustrasi dua fitur saja.
from sklearn.linear_model import LinearRegression as _LR
_wi = w.cat.codes.values; _ei = e.cat.codes.values
_Xd = np.hstack([np.eye(4)[_wi][:, 1:], np.eye(5)[_ei][:, 1:]])
_ad = _LR().fit(_Xd, x["target"].values)
_Pa = np.array([[_ad.predict(np.hstack([np.eye(4)[i][1:], np.eye(5)[j][1:]])[None, :])[0] for j in range(5)] for i in range(4)])
_Pc = P.values
_yt = x["target"].values
_rm = lambda a: float(np.sqrt(np.mean((_yt - a) ** 2)))
adit = {"peta_aditif": _Pa.round(1).tolist(), "selisih": (_Pc - _Pa).round(1).tolist(),
        "rmse_aditif": round(_rm(_ad.predict(_Xd)), 2), "rmse_sel": round(_rm(_Pc[_wi, _ei]), 2)}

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
    "koef_fitur": ["lag 1", "lag 2", "lag 3", "lag 6", "rata 6j"], "koef": koef, "korelasi_5_min": float(r5.min().round(2)), "korelasi_5_maks": float(r5.max().round(2)),
    "pohon": tebak[:5].round(0).tolist(), "rata_pohon": float(tebak.mean().round(1)), "n_pohon": int(len(tebak)), "pohon_min": float(tebak.min().round(0)), "pohon_maks": float(tebak.max().round(0)),
    "kasus": kasus, "garis15": gar,
    "n_baris_latih": int(len(d)), "adit": adit, "embun_sampel": x.sample(700, random_state=7)[["DEWP", "target"]].round(1).values.tolist(),
    "angin": list(P.index.astype(str)), "embun": list(P.columns.astype(str)),
    "peta": P.round(1).values.tolist(), "peta_n": N.values.tolist(),
    "embun_x": [float(i.left + 2.5) for i in g.index], "embun_rata": g["mean"].round(1).tolist(), "embun_n": g["count"].tolist(),
    "garis_x": gx[:, 0].tolist(), "garis_linear": lin.predict(gx).round(1).tolist(), "garis_pohon": tree.predict(gx).round(1).tolist(),
    "rmse_linear": round(rm(lin.predict(X)), 2), "rmse_pohon": round(rm(tree.predict(X)), 2), "sd_target": round(float(y.std()), 2),
    "ridge": [{"alpha": float(a), "rmse": float(r)} for a, r in zip(tr["alpha"], tr["RMSE rata-rata"])],
    "rf": [{"leaf": int(a), "mf": float(b), "rmse": float(r)} for a, b, r in zip(trf["min_samples_leaf"], trf["max_features"], trf["RMSE rata-rata"])],
}
KELUAR.write_text(json.dumps(out, ensure_ascii=False))
print(json.dumps(out['kasus'],ensure_ascii=False))
print(out['koef'], out['korelasi_5_min'], out['korelasi_5_maks'], out['pohon'], out['rata_pohon'])
print('r lag1 lag2', out['r_lag12'], out['garis_lag'])
print("korelasi maks/rata:", out["korelasi_maks_luar_diagonal"], out["korelasi_rata_luar_diagonal"])
print("ADIT:", adit); print("RMSE dalam sampel linear/pohon/sd:", out["rmse_linear"], out["rmse_pohon"], out["sd_target"])
print(pd.DataFrame(out["peta"], index=out["angin"], columns=out["embun"]).to_string())
print(pd.DataFrame(out["peta_n"], index=out["angin"], columns=out["embun"]).to_string())
print(list(zip(out["embun_x"], out["embun_rata"], out["embun_n"])))
print(out["ridge"], out["rf"])
print(naive.head(3).to_string())
