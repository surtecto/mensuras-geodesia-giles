"""Arma data/base/circunscripciones.json con las parcelas 2024: cada circunscripción y cada sección de la I, para los mapas de Análisis. Se corre una sola vez."""
import json,pathlib
from shapely.geometry import Polygon
from shapely.ops import unary_union,transform
from pyproj import Transformer
R=pathlib.Path(__file__).resolve().parent.parent; a=Transformer.from_crs(4326,22185,always_xy=True).transform; d=Transformer.from_crs(22185,4326,always_xy=True).transform
G={}
for p in json.load(open(R/'data/base/parcelas_2024.json'))['parcelas']:
    c,s=p['n'][:2]
    if not c: continue
    for pol in p['g']:
        x,y=pol[0][0],pol[0][1]; r=[(x/1e6,y/1e6)]
        for j in range(2,len(pol[0]),2): x+=pol[0][j]; y+=pol[0][j+1]; r.append((x/1e6,y/1e6))
        g=transform(a,Polygon(r)).buffer(0)
        for k in {c,f'I {s}' if c=='I' and s else c}: G.setdefault(k,[]).append(g)
out={}
for k,v in G.items():
    m=25 if ' ' not in k else 14
    u=unary_union([g.buffer(m,join_style=2) for g in v]).buffer(-m,join_style=2).simplify(12 if ' ' not in k else 4); ps=[q for q in getattr(u,'geoms',[u]) if q.area>(2e4 if ' ' not in k else 4e3)]
    out[k]=dict(km2=round(sum(g.area for g in v)/1e6,2),g=[[[[round(z,5 if ' ' not in k else 6) for z in d(*q)] for q in r.coords] for r in [p.exterior]+[h for h in p.interiors if h.length>400]] for p in ps])
json.dump(out,open(R/'data/base/circunscripciones.json','w'),separators=(',',':')); print({k:(v['km2'],len(v['g'])) for k,v in out.items()})
