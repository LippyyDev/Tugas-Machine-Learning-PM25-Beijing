"""Menyusun data nyata untuk animasi slide 5 (alur dari input sampai output) dari data latih saja.

Aturan:
- Hanya 9 berkas stasiun latih yang dibaca (Dingling, Wanliu, Shunyi tidak dibuka) dan hanya baris
  dengan target sebelum BATAS 2016-05-12 19:00. Data uji tidak dibuka.
- Fitur dan fold dibuat dengan logika yang sama seperti notebook utama (sel 23, 25, 34, 66):
  29 fitur, TimeSeriesSplit(n_splits=5, gap=24), SimpleImputer(median) lalu StandardScaler per fold.
- Keluaran dipakai sebagai contoh bergerak: satu pekan prediksi validasi fold 5 (Tiantan), satu baris fitur nyata,
  bobot Ridge dan kepentingan random forest (deskriptif pada data latih, bukan skor), dan potongan data mentah dengan nilai hilang.
- RMSE fold 5 hasil skrip dicocokkan dengan Hasil/Tabel/t5_tabel_*_per_fold.csv.

Cara menjalankan dari akar repositori:
    python -I "Presentasi/Presentasi Tahap 1-4/Skrip/bangun_data_slide5.py"
Keluaran: Skrip/data_slide5.json, lalu blok /*D5*/ ... /*D5END*/ di SLIDE5.html diganti dengan isinya.
"""
import json, pathlib, re

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.model_selection import TimeSeriesSplit
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

HERE = pathlib.Path(__file__).resolve().parent
AKAR = HERE.parents[2]
DATA = AKAR / "Data" / "Data Mentah"
TABEL = AKAR / "Hasil" / "Tabel"
SEED, HORIZON = 42, 24
STASIUN_LATIH = ["Aotizhongxin", "Changping", "Dongsi", "Guanyuan", "Gucheng", "Huairou", "Nongzhanguan", "Tiantan", "Wanshouxigong"]
KOLOM_ANGKA = ["PM2.5", "PM10", "SO2", "NO2", "CO", "O3", "TEMP", "PRES", "DEWP", "RAIN", "WSPM"]
RF_TETAP = dict(n_estimators=100, max_depth=None, max_samples=0.5, bootstrap=True, n_jobs=2)
ARAH = {a: i * 22.5 for i, a in enumerate(["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"])}
rmse = lambda y, p: float(np.sqrt(np.mean((y - p) ** 2)))

df = pd.concat([pd.read_csv(DATA / f"{s}.csv") for s in STASIUN_LATIH], ignore_index=True)
df["waktu"] = pd.to_datetime(df[["year", "month", "day", "hour"]])
df = df.sort_values(["station", "waktu"]).reset_index(drop=True)
jam_unik = np.sort(df["waktu"].unique())
BATAS = pd.Timestamp(jam_unik[int(len(jam_unik) * 0.8)])
assert BATAS == pd.Timestamp("2016-05-12 19:00"), BATAS
df = df[df["waktu"] < BATAS + pd.Timedelta(hours=HORIZON)]  # baris mentah dipakai hanya untuk membangun fitur latih (target < BATAS)
assert set(df["station"]) == set(STASIUN_LATIH)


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

# fold seperti notebook (sel 34)
jam_cv = pd.DatetimeIndex(np.sort(df[df["waktu"] < BATAS]["waktu"].unique()))
jam_cv = jam_cv[jam_cv < BATAS - pd.Timedelta(hours=HORIZON)]
folds = [(jam_cv[a], jam_cv[b]) for a, b in TimeSeriesSplit(n_splits=5, gap=24).split(jam_cv)]
assert [len(a) for a, _ in folds] == [4648, 9319, 13990, 18661, 23332] and all(len(b) == 4671 for _, b in folds)

# fold 5: latih dan prediksi validasi (naive, Ridge alpha=1000, RF leaf=200, mf=0.33)
jam_a, jam_b = folds[4]
a, b = X.index.isin(jam_a), X.index.isin(jam_b)
ada = X[b]["PM2.5"].notna().to_numpy()
pra = Pipeline([("isi", SimpleImputer(strategy="median")), ("skala", StandardScaler())])
Xa, ya = pra.fit_transform(X[a]), y[a].to_numpy()
Xv, yv = pra.transform(X[b][ada]), y[b][ada].to_numpy()
rid = Ridge(alpha=1000).fit(Xa, ya); p_r = rid.predict(Xv)
rf = RandomForestRegressor(min_samples_leaf=200, max_features=0.33, random_state=SEED, **RF_TETAP).fit(Xa, ya); p_f = rf.predict(Xv)
nv = X[b][ada]["PM2.5"].to_numpy()
cek = lambda f, k: pd.read_csv(TABEL / f)
rr = pd.read_csv(TABEL / "t5_tabel_ridge_per_fold.csv"); rfp = pd.read_csv(TABEL / "t5_tabel_rf_vs_ridge_per_fold.csv")
print(rr.tail(6)); print(rfp.tail(8))
r5 = dict(naive=rmse(yv, nv), ridge=rmse(yv, p_r), rf=rmse(yv, p_f)); print("RMSE fold 5 hasil skrip:", r5)

# satu pekan Tiantan di validasi fold 5
VT = X[b][ada]
idx = VT["stasiun"].eq("Tiantan") if "stasiun" in VT else None
vt = FL[b][ada]
m = (vt["stasiun"] == "Tiantan").to_numpy()
tt = vt.index[m]; ytt, ntt, rtt, ftt = yv[m], nv[m], p_r[m], p_f[m]
S = pd.DataFrame({"y": ytt, "naive": ntt, "ridge": rtt, "rf": ftt}, index=tt)
# jendela dipilih dengan aturan tetap: pekan 168 jam penuh yang memuat jam dengan PM2.5 target tertinggi di Tiantan fold 5
pk = S["y"].idxmax()
awal = pk - pd.Timedelta(hours=96)
W = S.reindex(pd.date_range(awal, periods=168, freq="h"))   # jam tanpa PM2.5 jam t tidak dinilai (celah di grafik)
ok = W["y"].notna().to_numpy()
rm = {k: rmse(W["y"].to_numpy()[ok], W[k].to_numpy()[ok]) for k in ("naive", "ridge", "rf")}
nul = lambda s: [None if np.isnan(v) else round(float(v), 1) for v in s]

# koefisien Ridge dan kepentingan RF pada seluruh data latih (deskriptif, bukan skor)
pra_all = Pipeline([("isi", SimpleImputer(strategy="median")), ("skala", StandardScaler())])
XA = pra_all.fit_transform(X); yA = y.to_numpy()
ridA = Ridge(alpha=1000).fit(XA, yA)
rfA = RandomForestRegressor(min_samples_leaf=200, max_features=0.33, random_state=SEED, **RF_TETAP).fit(XA, yA)
med = pra_all.named_steps["isi"].statistics_; mu = pra_all.named_steps["skala"].mean_; sd = pra_all.named_steps["skala"].scale_

# satu baris nyata (sama dengan slide 2: Tiantan, 14 Nov 2013 10.00)
t0 = pd.Timestamp("2013-11-14 10:00")
baris = FL[(FL["stasiun"] == "Tiantan")].loc[t0]
fv = {c: float(baris[c]) for c in KOL}
ex = json.load(open(HERE / "data_slide.json"))["contoh"]
assert ex["mulai"].startswith("2013-11-11")
i0 = int((t0 - pd.Timestamp(ex["mulai"])) / pd.Timedelta(hours=1))
assert ex["pm25"][i0] == fv["PM2.5"] and ex["pm25"][i0 + 24] == float(baris["target"]), (ex["pm25"][i0], baris["target"])
z = {c: float((fv[c] - mu[i]) / sd[i]) for i, c in enumerate(KOL)}
bobot = {c: float(ridA.coef_[i]) for i, c in enumerate(KOL)}
penting = {c: float(rfA.feature_importances_[i]) for i, c in enumerate(KOL)}

# potongan data mentah nyata dengan nilai hilang (Tiantan, 26 Jan 2014 08.00 sampai 15.00)
kolom_mentah = ["year", "month", "day", "hour", "PM2.5", "PM10", "SO2", "NO2", "CO", "O3", "TEMP", "PRES", "DEWP", "RAIN", "wd", "WSPM"]
raw = df[(df["station"] == "Tiantan") & (df["waktu"] >= "2014-01-26 08:00") & (df["waktu"] <= "2014-01-26 15:00")][kolom_mentah]
rawl = [[(None if (isinstance(v, float) and np.isnan(v)) else (v if isinstance(v, str) else float(v))) for v in r] for r in raw.itertuples(index=False)]
assert sum(v is None for r in rawl for v in r) >= 2

# satu baris nyata dengan fitur kosong: jam sesudah potongan mentah (Tiantan, 26 Jan 2014 15.00), sebelum dan sesudah praproses
tk = pd.Timestamp("2014-01-26 15:00")
bk = FL[FL["stasiun"] == "Tiantan"].loc[tk]
assert bk[KOL].isna().sum() >= 2
vec = bk[KOL].to_numpy(dtype=float)
imp = np.where(np.isnan(vec), med, vec)
zk = (imp - mu) / sd
lubang = {"waktu": str(tk), "nilai": [None if np.isnan(v) else float(v) for v in vec],
          "isi": [float(v) for v in imp], "z": [float(v) for v in zk], "kosong": [c for c, v in zip(KOL, vec) if np.isnan(v)]}

# serie PM2.5 nyata untuk gambar fitur: 72 jam sebelum t sampai t+24 (Tiantan)
d_t = df[df["station"] == "Tiantan"].set_index("waktu")["PM2.5"]
srie = d_t.loc[t0 - pd.Timedelta(hours=72): t0 + pd.Timedelta(hours=24)]
assert len(srie) == 97 and srie.notna().all()

# learning curve Ridge dari data slide 8 (hasil notebook 6.1)
lc = json.load(open(HERE / "data_slide8.json"))["lc"]["ridge"]

out = {
 "kolom": KOL, "ada_baris": 246798,
 "baris": {"stasiun": "Tiantan", "waktu": str(t0), "nilai": fv, "z": z, "target": float(baris["target"])},
 "bobot_ridge": bobot, "penting_rf": penting, "median": {c: float(med[i]) for i, c in enumerate(KOL)},
 "mentah": {"stasiun": "Tiantan", "kolom": kolom_mentah, "baris": rawl},
 "lubang": lubang, "serie": {"mulai": str(t0 - pd.Timedelta(hours=72)), "pm25": [float(v) for v in srie]},
 "lc_ridge": {"frak": lc["frak"], "latih": lc["latih"], "val": lc["val"]},
 "pekan": {"stasiun": "Tiantan", "fold": 5, "mulai": str(W.index[0]), "jam": 168, "jam_dinilai": int(ok.sum()),
           "aktual": nul(W["y"]), "naive": nul(W["naive"]), "ridge": nul(W["ridge"]), "rf": nul(W["rf"]),
           "rmse_pekan": {k: round(v, 2) for k, v in rm.items()}},
 "rmse_fold5_skrip": {k: round(v, 3) for k, v in r5.items()},
}
(HERE / "data_slide5.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
html = HERE.parent / "SLIDE5.html"
if html.exists():
    s = html.read_text(encoding="utf-8")
    blok = "/*D5*/" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "/*D5END*/"
    s2, n = re.subn(r"/\*D5\*/.*?/\*D5END\*/", lambda mm: blok, s, flags=re.S)
    geo = json.load(open(HERE / "geo_slide1.json"))
    gb = "/*GEO5*/" + json.dumps({"dist": geo["dist"], "st": geo["st"]}, ensure_ascii=False, separators=(",", ":")) + "/*GEO5END*/"
    s2, n2 = re.subn(r"/\*GEO5\*/.*?/\*GEO5END\*/", lambda mm: gb, s2, flags=re.S)
    if n or n2: html.write_text(s2, encoding="utf-8")
    print("blok D5 diganti:", n, "| blok GEO5 diganti:", n2)
print("selesai")
