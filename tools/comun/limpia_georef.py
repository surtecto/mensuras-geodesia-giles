"""python3 limpia_georef.py AAAA : quita la superposicion del escaneo cuando el plano se armo con coordenadas en metros y no en pixeles"""
import sys,json; sys.path.insert(0,'/home/user/work/s')
from ubicar import cargar
from pyproj import Transformer
import numpy as np
y=sys.argv[1]; D=cargar(y); T=Transformer.from_crs(4326,22185,always_xy=True); f=f'/home/user/surtecto/mensuras-geodesia-giles/data/{y}/planos.json'; L=json.load(open(f)); c=[];k=[]
for x in L:
    g=x.get('georef')
    if not g or x['n'] not in D: continue
    p=[np.array(T.transform(b,a)) for a,b in g]; e=np.hypot(*(p[1]-p[0]))/x['img_w']; q=D[x['n']]
    if abs(e-1)<.03 and not q.get('wh'):
        if True: x.pop('georef'); x.pop('georef_error_m',None); c.append(x['n'])
        else: k.append(x['n'])
if c: json.dump(L,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print(y,'quitados',c,'dudosos',k)
