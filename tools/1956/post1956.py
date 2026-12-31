"""Pasos propios de 1956 despues del ajuste comun (cerrar.py los corre solo)."""
from shapely.geometry import Polygon
def calle34(r):
    # 34: el costado sudeste de la calle es el lindero 2024 entre 631w/631x y 631t/631u (los lotes 631t y 631u dan su superficie desde ahi);
    # la calle de 16 m queda del lado de 631s.
    import numpy as np
    from shapely.ops import split
    from shapely.geometry import LineString
    from engine import G
    c=list(G.loc[G.i==8627].geometry.iloc[0].exterior.coords); l=np.array(min(c,key=lambda p:abs(p[0]-5550839)+abs(p[1]-6195502))); o=np.array(min(c,key=lambda p:abs(p[0]-5550336)+abs(p[1]-6194982)))
    u=(o-l)/np.linalg.norm(o-l); n=np.array((u[1],-u[0])); A=np.array(r['V']['A']); n=n if (A-l)@n>0 else -n
    ln=lambda d:LineString([l+n*d-u*300,o+n*d+u*600]); pe=next(g for t,_,g,s in r['P'] if t=='perimetro'); lado=lambda g,d:(np.array(g.representative_point().coords[0])-l)@n>d
    f1=[g for g in split(pe,ln(0)).geoms]; no=[g for g in f1 if lado(g,0)]; su=[g for g in f1 if not lado(g,0)]; assert len(no)==len(su)==1
    f2=list(split(no[0],ln(16)).geoms); S=max(f2,key=lambda g:g.area); C=min(f2,key=lambda g:g.area)
    q=np.array(r['V']['q']); w=list(split(su[0],LineString([o+(o-q)*.01,q+(q-o)*.01])).geoms); assert len(w)==2 and len(f2)==2
    t,v=sorted(w,key=lambda g:-g.centroid.y); m={'631s':S,'631t':t,'631u':v,'Calle':C}
    r['P']=[(a,b,m.get(b,g),s) for a,b,g,s in r['P']]
    print('post1956 34:',{k:round(g.area) for k,g in m.items()})

def post(B,R):
    if 34 in B: calle34(B[34])
    # 17: su costado norte es el mismo limite que el costado sur del 10. La parcela 451s de hoy es unos 10 m mas ancha que en el plano:
    # se llevan A y B a ese limite, con los vertices del 10.
    if 17 not in B or not (10 in B): return
    r=B[17]; L=list(B[10]['P'][0][2].exterior.coords)[:-1]; D,C=L[12],L[7]; A0,B0=r['V']['A'],r['V']['B']
    if ((A0[0]-D[0])**2+(A0[1]-D[1])**2)**.5>20 or ((B0[0]-C[0])**2+(B0[1]-C[1])**2)**.5>20: raise SystemExit('post1956: revisar vertices del 10')
    q=lambda p: min(((abs(p[0]-a[0])+abs(p[1]-a[1]),b) for a,b in ((A0,D),(B0,C))),key=lambda t:t[0])
    def g2(g):
        c=list(g.exterior.coords)[:-1]; o=[q(p)[1] if q(p)[0]<.01 else p for p in c]
        k=next((i for i in range(len(o)) if {o[i],o[(i+1)%len(o)]}=={D,C}),None)
        if k is not None:
            m=L[8:12] if o[k]==C else L[8:12][::-1]; o=o[:k+1]+m+o[k+1:]
        return Polygon(o)
    r['P']=[(t,l,g2(g),s) for t,l,g,s in r['P']]; r['V'].update(A=D,B=C)
