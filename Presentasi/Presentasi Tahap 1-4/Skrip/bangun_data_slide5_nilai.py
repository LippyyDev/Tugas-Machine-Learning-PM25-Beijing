"""Menyusun angka nyata untuk mode "Nilai nyata" di slide 5: median, rata-rata dan skala standardisasi, bobot dan intersep Ridge (alpha 1000),
serta dua baris contoh dari data latih (Tiantan) beserta prediksi dan targetnya.

Aturan:
- Hanya 9 berkas stasiun latih yang dibaca (Dingling, Wanliu, Shunyi tidak dibuka) dan hanya baris dengan target sebelum BATAS 2016-05-12 19:00.
  Data uji tidak dibuka.
- Fitur dibuat dengan logika yang sama seperti notebook utama: 29 fitur, 246.798 baris latih.
- Praproses dan model sama dengan latih_final() di notebook (sel 63): SimpleImputer(median), StandardScaler, Ridge(alpha=1000), dilatih pada seluruh data latih 9 stasiun.
- Random forest (konfigurasi beku notebook) dilatih sekali pada data yang sama hanya untuk menampilkan ramalannya pada kedua contoh (tetap, tidak ikut berubah saat fitur dimatikan).
- Prediksi hitung tangan (intersep + jumlah bobot x z) dicocokkan dengan Pipeline.predict (selisih harus di bawah 1e-8), supaya rumus yang tampil di slide
  benar-benar sama dengan model.
- Kedua baris contoh berasal dari data latih, jadi model sudah melihatnya. Prediksinya hanya ilustrasi cara hitung, bukan bukti kinerja.

Cara menjalankan dari akar repositori:
    python -I "Presentasi/Presentasi Tahap 1-4/Skrip/bangun_data_slide5_nilai.py"
Keluaran: Skrip/data_slide5_nilai.json, lalu blok /*DN5*/ ... /*DN5END*/ di SLIDE5.html diganti dengan isinya.
"""
import json, pathlib, re

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

HERE = pathlib.Path(__file__).resolve().parent
AKAR = HERE.parents[2]
DATA = AKAR / "Data" / "Data Mentah"
HORIZON, ALPHA, SEED = 24, 1000.0, 42
RF_TETAP = dict(n_estimators=100, max_depth=None, max_samples=0.5, bootstrap=True, n_jobs=2)   # sama dengan notebook
LEAF, MAXF = 200, 0.33                                                                   # konfigurasi beku notebook (sel 63)
STASIUN_LATIH = ["Aotizhongxin", "Changping", "Dongsi", "Guanyuan", "Gucheng", "Huairou", "Nongzhanguan", "Tiantan", "Wanshouxigong"]
KOLOM_ANGKA = ["PM2.5", "PM10", "SO2", "NO2", "CO", "O3", "TEMP", "PRES", "DEWP", "RAIN", "WSPM"]
ARAH = {a: i * 22.5 for i, a in enumerate(["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"])}

df = pd.concat([pd.read_csv(DATA / f"{s}.csv") for s in STASIUN_LATIH], ignore_index=True)
df["waktu"] = pd.to_datetime(df[["year", "month", "day", "hour"]])
df = df.sort_values(["station", "waktu"]).reset_index(drop=True)
jam_unik = np.sort(df["waktu"].unique())
BATAS = pd.Timestamp(jam_unik[int(len(jam_unik) * 0.8)])
assert BATAS == pd.Timestamp("2016-05-12 19:00"), BATAS
df = df[df["waktu"] < BATAS + pd.Timedelta(hours=HORIZON)]


def buat_fitur(d0):
    d = d0.set_index("waktu").sort_index()
    f = pd.DataFrame(index=d.index)
    f["target"] = d["PM2.5"].shift(-HORIZON)
    for k in KOLOM_ANGKA:
        f[k] = d[k]
    for j in [1, 2, 3, 6, 12, 24, 48]:
        f[f"PM2.5_lag{j}"] = d["PM2.5"].shift(j)
    for w in [6, 24, 72]:
        f[f"PM2.5_rata{w}j"] = d["PM2.5"].rolling(w, min_periods=w // 2).mean()
    sudut = d["wd"].map(ARAH)
    f["angin_sin"], f["angin_cos"] = np.sin(np.radians(sudut)), np.cos(np.radians(sudut))
    f["jam_sin"], f["jam_cos"] = np.sin(2 * np.pi * d.index.hour / 24), np.cos(2 * np.pi * d.index.hour / 24)
    f["hari_sin"], f["hari_cos"] = np.sin(2 * np.pi * d.index.dayofweek / 7), np.cos(2 * np.pi * d.index.dayofweek / 7)
    f["bulan_sin"], f["bulan_cos"] = np.sin(2 * np.pi * d.index.month / 12), np.cos(2 * np.pi * d.index.month / 12)
    return f


bagian = []
for s in STASIUN_LATIH:
    f = buat_fitur(df[df["station"] == s]); f.insert(0, "stasiun", s); bagian.append(f)
F = pd.concat(bagian)
wt = F.index + pd.Timedelta(hours=HORIZON)
FL = F[(wt < BATAS) & F["target"].notna()]
assert FL.index.max() + pd.Timedelta(hours=HORIZON) < BATAS
KOL = [c for c in FL.columns if c not in ("stasiun", "target")]
assert len(KOL) == 29 and len(FL) == 246798, (len(KOL), len(FL))
X, y = FL[KOL], FL["target"]

pra = Pipeline([("isi", SimpleImputer(strategy="median")), ("skala", StandardScaler())])
XA = pra.fit_transform(X)
ridge = Ridge(alpha=ALPHA).fit(XA, y.to_numpy())
med = pra.named_steps["isi"].statistics_
mu, sd = pra.named_steps["skala"].mean_, pra.named_steps["skala"].scale_
w, b0 = ridge.coef_, float(ridge.intercept_)
rf = RandomForestRegressor(min_samples_leaf=LEAF, max_features=MAXF, random_state=SEED, **RF_TETAP).fit(XA, y.to_numpy())
assert abs(b0 - float(y.mean())) < 1e-6          # Ridge dengan fitur terstandar: intersep = rata-rata target latih


def contoh(kode, stasiun, waktu, judul):
    t = pd.Timestamp(waktu)
    r = FL[FL["stasiun"] == stasiun].loc[t]
    vec = r[KOL].to_numpy(dtype=float)
    imp = np.where(np.isnan(vec), med, vec)
    z = (imp - mu) / sd
    tangan = b0 + float(np.sum(w * z))
    mesin = float(ridge.predict(pra.transform(r[KOL].to_frame().T.astype(float)))[0])
    assert abs(tangan - mesin) < 1e-8, (tangan, mesin)
    assert abs(float(pra.transform(r[KOL].to_frame().T.astype(float))[0] @ w) + b0 - mesin) < 1e-8
    return {"kode": kode, "judul": judul, "stasiun": stasiun, "waktu": str(t), "target": float(r["target"]),
            "mentah": [None if np.isnan(v) else float(v) for v in vec], "isi": [float(v) for v in imp],
            "z": [float(v) for v in z], "prediksi": mesin, "rf": float(rf.predict(z.reshape(1, -1))[0]), "kosong": [c for c, v in zip(KOL, vec) if np.isnan(v)]}


A = contoh("A", "Tiantan", "2013-11-14 10:00", "Semua fitur terisi")
B = contoh("B", "Tiantan", "2014-01-26 15:00", "Ada fitur kosong")
assert len(A["kosong"]) == 0 and len(B["kosong"]) >= 2

out = {"kolom": KOL, "alpha": ALPHA, "n_latih": int(len(FL)), "intersep": b0,
       "median": [float(v) for v in med], "rata": [float(v) for v in mu], "skala": [float(v) for v in sd],
       "bobot": [float(v) for v in w], "contoh": [A, B]}
(HERE / "data_slide5_nilai.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
html = HERE.parent / "SLIDE5.html"
if html.exists():
    s = html.read_text(encoding="utf-8")
    blok = "/*DN5*/" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "/*DN5END*/"
    s2, n = re.subn(r"/\*DN5\*/.*?/\*DN5END\*/", lambda mm: blok, s, flags=re.S)
    if n: html.write_text(s2, encoding="utf-8")
    print("blok DN5 diganti:", n)
for c in (A, B):
    print(c["kode"], c["waktu"], "target", c["target"], "prediksi Ridge", round(c["prediksi"], 3), "RF", round(c["rf"], 3), "kosong:", c["kosong"])
print("intersep", round(b0, 4), "| selesai")
