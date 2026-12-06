"""Menanam geometri peta untuk SLIDE2.html (scene 2: 12 stasiun di peta Beijing).

Sumber: Skrip/geo_slide1.json (keluaran bangun_geo_slide1.py: 16 distrik Beijing dari paket npm echarts 4.9.0
dan 12 POSISI PERKIRAAN stasiun; dataset tidak memuat koordinat). Hanya kunci 'dist' dan 'st' yang dipakai
(batas provinsi Tiongkok tidak dibutuhkan slide 2). Hanya untuk ilustrasi, bukan peta resmi.
Hasilnya ditulis di antara penanda /*GEO2*/ ... /*GEO2END*/ di SLIDE2.html.
Jalankan dari folder Skrip: python3 bangun_geo_slide2.py
"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
g = json.load(open(os.path.join(H, 'geo_slide1.json')))
out = {'dist': g['dist'], 'st': g['st']}
js = json.dumps(out, separators=(',', ':'), ensure_ascii=False)
p = os.path.join(H, '..', 'SLIDE2.html')
s = open(p, encoding='utf-8').read()
s2 = re.sub(r'/\*GEO2\*/.*?/\*GEO2END\*/', lambda m: '/*GEO2*/' + js + '/*GEO2END*/', s, count=1, flags=re.S)
assert s2 != s or js in s, 'penanda tidak ditemukan'
open(p, 'w', encoding='utf-8').write(s2)
print('ok', len(js), 'byte')
