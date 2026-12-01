"""Menyusun geometri peta untuk sampul (SLIDE1.html): batas provinsi Tiongkok dan 16 distrik Beijing.

Sumber batas: paket npm echarts 4.9.0 (map/json/china.json dan map/json/province/beijing.json), didekode,
disederhanakan (Douglas-Peucker), lalu ditanam di antara penanda /*GEO*/ ... /*GEOEND*/ di SLIDE1.html.
Hanya untuk ilustrasi, bukan peta resmi. Koordinat 12 stasiun di bawah adalah POSISI PERKIRAAN (dataset tidak memuat
koordinat); semuanya diperiksa jatuh di distrik yang benar (titik di dalam poligon).
Jalankan dari folder Skrip: python3 bangun_geo_slide1.py   (butuh npm dan akses ke registry npm)
"""
import json, math, os, subprocess, tarfile, tempfile, re
TMP=tempfile.mkdtemp()
subprocess.run(['npm','pack','echarts@4.9.0'],cwd=TMP,check=True,capture_output=True)
with tarfile.open(os.path.join(TMP,'echarts-4.9.0.tgz')) as t:
    for m in ('package/map/json/china.json','package/map/json/province/beijing.json'): t.extract(m,TMP)
B=os.path.join(TMP,'package/map/json/')
def dec(s,off,sc=1024):
    px,py=off; out=[]
    for i in range(0,len(s),2):
        x=ord(s[i])-64; y=ord(s[i+1])-64
        x=(x>>1)^(-(x&1)); y=(y>>1)^(-(y&1))
        px+=x; py+=y; out.append((px/sc,py/sc))
    return out
def rings(ft):
    g=ft['geometry']; r=[]
    if g['type']=='Polygon':
        for c,o in zip(g['coordinates'],g['encodeOffsets']): r.append(dec(c,o))
    else:
        for poly,offs in zip(g['coordinates'],g['encodeOffsets']):
            for c,o in zip(poly,offs): r.append(dec(c,o))
    return r
def dp(pts,eps):
    if len(pts)<3: return pts
    keep=[False]*len(pts); keep[0]=keep[-1]=True; st=[(0,len(pts)-1)]
    while st:
        a,b=st.pop(); ax,ay=pts[a]; bx,by=pts[b]; dx,dy=bx-ax,by-ay; L=math.hypot(dx,dy) or 1e-12
        m=-1;mi=-1
        for i in range(a+1,b):
            d=abs((pts[i][0]-ax)*dy-(pts[i][1]-ay)*dx)/L
            if d>m:m=d;mi=i
        if m>eps: keep[mi]=True; st.append((a,mi)); st.append((mi,b))
    return [p for p,k in zip(pts,keep) if k]
def dpring(r,eps):
    if r[0]==r[-1]: r=r[:-1]
    k=max(range(len(r)),key=lambda i:(r[i][0]-r[0][0])**2+(r[i][1]-r[0][1])**2)
    a=dp(r[:k+1],eps); b=dp(r[k:]+[r[0]],eps)
    return a[:-1]+b[:-1]
def area(r): return abs(sum(r[i][0]*r[(i+1)%len(r)][1]-r[(i+1)%len(r)][0]*r[i][1] for i in range(len(r))))/2
def pip(x,y,r):
    c=False
    for i in range(len(r)):
        x1,y1=r[i]; x2,y2=r[(i+1)%len(r)]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
NAME={'台湾':'Taiwan','河北':'Hebei','山西':'Shanxi','内蒙古':'Nei Mongol','辽宁':'Liaoning','吉林':'Jilin','黑龙江':'Heilongjiang','江苏':'Jiangsu','浙江':'Zhejiang','安徽':'Anhui','福建':'Fujian','江西':'Jiangxi','山东':'Shandong','河南':'Henan','湖北':'Hubei','湖南':'Hunan','广东':'Guangdong','广西':'Guangxi','海南':'Hainan','四川':'Sichuan','贵州':'Guizhou','云南':'Yunnan','西藏':'Xizang','陕西':'Shaanxi','甘肃':'Gansu','青海':'Qinghai','宁夏':'Ningxia','新疆':'Xinjiang','北京':'Beijing','天津':'Tianjin','上海':'Shanghai','重庆':'Chongqing','香港':'Hong Kong','澳门':'Macau'}
DIS={'东城区':'Dongcheng','西城区':'Xicheng','朝阳区':'Chaoyang','丰台区':'Fengtai','石景山区':'Shijingshan','海淀区':'Haidian','门头沟区':'Mentougou','房山区':'Fangshan','通州区':'Tongzhou','顺义区':'Shunyi','昌平区':'Changping','大兴区':'Daxing','怀柔区':'Huairou','平谷区':'Pinggu','密云区':'Miyun','延庆区':'Yanqing'}
ST=[('Aotizhongxin',39.982,116.397,0),('Changping',40.220,116.230,0),('Dingling',40.292,116.220,1),('Dongsi',39.929,116.417,0),('Guanyuan',39.929,116.339,0),('Gucheng',39.914,116.184,0),('Huairou',40.328,116.628,0),('Nongzhanguan',39.937,116.461,0),('Shunyi',40.127,116.655,1),('Tiantan',39.886,116.407,0),('Wanliu',39.987,116.287,1),('Wanshouxigong',39.878,116.352,0)]
def pack(r,nd): return [round(v,nd) for p in r for v in p]
c=json.load(open(B+'china.json',encoding='utf-8')); b=json.load(open(B+'province/beijing.json',encoding='utf-8'))
prov=[]; tot=0
for ft in c['features']:
    n=NAME[ft['properties']['name']]; rs=[]
    for r in rings(ft):
        if area(r)<0.04 and n!='Hainan': continue
        s=dpring(r,0.045 if n not in ('Beijing','Tianjin','Hebei') else 0.012)
        if len(s)>=4: rs.append(pack(s,2)); tot+=len(s)
    prov.append({'n':n,'r':rs})
print('prov pts',tot)
dist=[]; dt=0; dr={}
for ft in b['features']:
    n=DIS[ft['properties']['name']]; rs=[]
    for r in rings(ft):
        s=dpring(r,0.0025); rs.append(pack(s,4)); dt+=len(s); dr[n]=dr.get(n,[])+[r]
    dist.append({'n':n,'r':rs})
print('dist pts',dt)
for n,la,lo,t in ST:
    print(n,[k for k,rs in dr.items() if any(pip(lo,la,r) for r in rs)])
out={'prov':prov,'dist':dist,'st':[{'n':n,'la':la,'lo':lo,'t':t} for n,la,lo,t in ST]}
s=json.dumps(out,separators=(',',':'),ensure_ascii=False); print(len(s))
HERE=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(HERE,'geo_slide1.json'),'w',encoding='utf-8').write(s)
p=os.path.join(HERE,'..','SLIDE1.html'); h=open(p,encoding='utf-8').read()
h2=re.sub(r'/\*GEO\*/.*?/\*GEOEND\*/',lambda m:'/*GEO*/'+s+'/*GEOEND*/',h,count=1,flags=re.S)
assert h2!=h or '/*GEO*/'+s+'/*GEOEND*/' in h
open(p,'w',encoding='utf-8').write(h2); print('SLIDE1.html diperbarui')
