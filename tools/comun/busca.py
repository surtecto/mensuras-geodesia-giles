"""python3 busca.py 1946 n:rot[:x:y:radio] ...  Busca por forma en todo el partido (o en un radio) los planos sin nomenclatura vigente."""
import os,sys; os.chdir('/home/user/work')
from ubicar import *; from search import search
D=cargar(sys.argv[1]); 
def f(a):
    k,r,*z=a.split(':'); X,ps,_=build(D[int(k)]); o=unary_union([g for t,l,g,s in ps if t=='perimetro']); o=o if o.geom_type=='Polygon' else o.convex_hull; s=''
    for v,h in search(o,float(r),drot=12,top=5,reg=[float(t) for t in z] if z else None):
        p=G.iloc[SI.query(Point(h[1],h[2]),predicate='within')]; s+=f"{k} {v:.3f} rot {math.degrees(h[0]):.1f} c {h[1]:.0f} {h[2]:.0f} {list(p.ci+'/'+p.pa)}\n"
    return s
from multiprocessing import Pool
with Pool() as p:
    for s in p.imap(f,sys.argv[2:]): print(s,flush=True)
