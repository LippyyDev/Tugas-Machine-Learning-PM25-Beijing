"""Menyusun data slide 9 (Tahap 7) dari tabel hasil di Hasil/Tabel.
Hanya membaca tabel dan t7_prediksi_uji.csv (prediksi tersimpan). TIDAK membuka fitur_uji.csv.
Menulis data_slide9.json dan mengganti blok /*D9*/ ... /*D9END*/ di SLIDE9.html."""
import json, re
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
T = HERE.parents[2] / "Hasil" / "Tabel"
out = {}

r = pd.read_csv(T / "t7_tabel_galat_rentang.csv")
out["rentang"] = [{"r": x["rentang"], "baris": int(x["baris"]), "ridge": round(float(x["RMSE Ridge"]), 1),
                   "naive": round(float(x["RMSE naive"]), 1), "selisih": round(float(x.iloc[5]), 1)} for _, x in r.iterrows()]

m = pd.read_csv(T / "t7_tabel_galat_musim.csv").set_index("musim")
out["musim"] = {k: round(float(m.loc[k, "RMSE Ridge"]), 1) for k in m.index}
out["musim_baris"] = {k: int(m.loc[k, "baris"]) for k in m.index}

g = pd.read_csv(T / "t7_tabel_galat_tinggi.csv").set_index("ambang")
out["tinggi"] = {str(a): {"n": int(g.loc[a, "jam kejadian nyata"]), "ridge": float(g.loc[a, "terdeteksi Ridge (%)"]),
                          "naive": float(g.loc[a, "terdeteksi naive (%)"]), "aktual": float(g.loc[a, "rata-rata aktual"]),
                          "prediksi": float(g.loc[a, "rata-rata prediksi Ridge"])} for a in g.index}

P = pd.read_csv(T / "t7_prediksi_uji.csv")
e = (P["aktual"] - P["ridge"]) ** 2
k = int(len(P) * 0.10)
out["galat_besar"] = {"persen_jumlah_kuadrat": round(float(e.sort_values(ascending=False).head(k).sum() / e.sum() * 100), 1),
                      "persen_dingin": round(float(pd.read_csv(T / "t7_tabel_profil_salah_besar.csv", index_col=0).loc["musim dingin (%)", "salah besar"]), 1),
                      "persen_data_dingin": round(out["musim_baris"]["dingin"] / sum(out["musim_baris"].values()) * 100, 1)}

f = pd.read_csv(T / "t7_tabel_kepentingan_fitur.csv")
out["fitur"] = [{"n": x["kelompok"], "k": int(x["jumlah fitur"]), "naik": round(float(x["kenaikan RMSE rata-rata"]), 2),
                 "sd": round(float(x["sd antar pengulangan"]), 2)} for _, x in f.iterrows()]

s = pd.read_csv(T / "t7_tabel_per_stasiun.csv")
out["stasiun"] = [{"n": x["stasiun"], "uji": x["kelompok_uji"] == "stasiun_uji", "rata": round(float(x["rata-rata PM2.5 aktual"]), 1),
                   "rmse": round(float(x["RMSE Ridge"]), 1), "naive": round(float(x["RMSE naive"]), 1),
                   "gain": round(float(x["perbaikan RMSE vs naive (%)"]), 1), "rec150": round(float(x["terdeteksi Ridge > 150 (%)"]), 1)}
                  for _, x in s.iterrows()]
out["korelasi"] = round(float(np.corrcoef(s["RMSE Ridge"], s["rata-rata PM2.5 aktual"])[0, 1]), 2)
out["gain_min"], out["gain_maks"] = round(float(s["perbaikan RMSE vs naive (%)"].min()), 1), round(float(s["perbaikan RMSE vs naive (%)"].max()), 1)

(HERE / "data_slide9.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
html = HERE.parent / "SLIDE9.html"
if html.exists():
    t = html.read_text(encoding="utf-8")
    blok = "/*D9*/" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "/*D9END*/"
    t2, n = re.subn(r"/\*D9\*/.*?/\*D9END\*/", lambda mm: blok, t, flags=re.S)
    assert n == 1
    html.write_text(t2, encoding="utf-8")
print(json.dumps({k: out[k] for k in ("galat_besar", "korelasi", "gain_min", "gain_maks", "tinggi")}, ensure_ascii=False))
