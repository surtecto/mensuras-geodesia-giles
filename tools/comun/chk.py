import sys,importlib; sys.path.insert(0,'/home/user/work/s')
from engine import *
def build(P):
    if 'exact' in P: X={k:np.array(p,float) for k,p in P['exact'].items()}; rs=[]
    else: n,Y,rs=solve(P); X=dict(zip(n,Y))
    polys=[(t,l,Polygon([X[k] for k in vs]),sd) for t,l,vs,sd in P['polys']]
    if P.get('perim_from'):
        u=unary_union([p.buffer(P['perim_buf'],join_style=2) for t,l,p,s in polys if t=='lote']).buffer(-P['perim_buf'],join_style=2)
        polys.insert(0,('perimetro','',u,None))
    return X,polys,rs
if __name__=='__main__':
    for m in sys.argv[1:]:
        M=importlib.import_module(m)
        for k,p in M.P.items():
            X,polys,rs=build(p); bad=[r for r in rs if abs(r[2])>max(.3,r[1]*.003)]
            print(k,'LADOS mal:',bad); print('   ',' '.join(f"{t[0]}{l}:{g.area:.0f}/{s or 0:.0f}{'' if not s else f'({(g.area/s-1)*100:+.1f}%)'}{'' if g.is_valid else '!INV'}" for t,l,g,s in polys))
        if hasattr(M,'P46cl'): print('cierre 46',M.P46cl)
