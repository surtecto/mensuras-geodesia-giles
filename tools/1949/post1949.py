"""Paso propio de 1949 después del ajuste común.
94-11-1949, lote B: el plano lo pone a 173,37 m del lote A, cruzando la vía; en 2024 la zona del ferrocarril es más angosta.
Se lo lleva a su parcela (Secc. A Mz. 5 Parc. 3a y 4), que tiene la misma forma y casi la misma superficie."""
from shapely.geometry import Polygon
B={'13':(5533887.8,6170636.7),'14':(5533909.0,6170695.2),'12':(5533964.5,6170640.4)}
Q=dict(A=(5551698,6185350),B=(5552401,6184712),C=(5552065,6184506),D=(5551442,6185072))
def p40(O):
    """94-40-1949: 194a+194b+194c suman lo mismo que el plano (2 %), con otro reparto de largo y ancho. Se lleva cada esquina a la suya."""
    if 40 not in O or O[40].get('post'): return
    import numpy as np
    r=O[40]; V=r['V']; S=[V[k] for k in 'ABCD']; T=[Q[k] for k in 'ABCD']; o=np.array(S[0],float); w=np.array(T[0],float); M=[];z=[]
    for (x,y),(u,v) in zip(S,T):
        x,y=x-o[0],y-o[1]; u,v=u-w[0],v-w[1]; M+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; z+=[u,v]
    h=np.linalg.lstsq(np.array(M,float),np.array(z,float),rcond=None)[0]
    def f(q): x,y=q[0]-o[0],q[1]-o[1]; k=h[6]*x+h[7]*y+1; return ((h[0]*x+h[1]*y+h[2])/k+w[0],(h[3]*x+h[4]*y+h[5])/k+w[1])
    r['P']=[(t,l,Polygon([f(c) for c in g.exterior.coords]),s) for t,l,g,s in r['P']]; r['V']={k:f(v) for k,v in V.items()}; r['post']=True
    print('1949: 40 llevado a 194a, b y c',[(l,round(g.area),s) for t,l,g,s in r['P']])
def post(O,U):
    p40(O)
    if 11 not in O or O[11].get('post'): return
    r=O[11]; g=Polygon([B[k] for k in('13','14','12')]); r['P']=[(t,l,g if l in('B','Lote B (3)') else q,s) for t,l,q,s in r['P']]; r['V'].update(B); r['post']=True
    print('1949: lote B del 11 en su parcela',round(g.area))
def sin_huecos(g):
    """Parte un polígono con huecos (la red de calles) en piezas simples."""
    from shapely.geometry import box
    if not g.interiors: return [g]
    c=Polygon(g.interiors[0]).centroid; a,b,d,e=g.bounds; S=[]
    for q in (box(a-1,b-1,c.x,e+1),box(c.x,b-1,d+1,e+1)):
        for h in getattr(g.intersection(q),'geoms',[g.intersection(q)]):
            if h.geom_type=='Polygon' and h.area>1: S+=sin_huecos(h)
    return S
def p52(O):
    """94-52-1949: las calles entre quintas y chacras son lo que queda del contorno al sacar los lotes."""
    from shapely.ops import unary_union
    if 52 not in O or O[52].get('post'): return
    r=O[52]; L=unary_union([g.buffer(.3,join_style=2) for t,l,g,s in r['P'] if t=='lote']); N=[]
    for t,l,g,s in r['P']:
        if t!='perimetro': continue
        d=g.buffer(0).difference(L).buffer(-1).buffer(1,join_style=2)
        for h in getattr(d,'geoms',[d]):
            if h.area>50: N+=[('afectada','Calles del '+l.lower().replace('lote a','lote A').replace('lote c','lote C'),q,None) for q in sin_huecos(h)]
    r['P']=list(r['P'])+N; r['post']=True; print('1949: calles del 52',len(N),round(sum(x[2].area for x in N)))
_post=post
def post(O,U): p52(O); _post(O,U)
