"""Paso propio de 1950: tiras angostas que el ajuste a 2024 aplasta contra el límite.
94-14: el lote B1 (1,15 m) va al sur de la parcela 4a y hoy forma parte de la 5a. 94-27: el excedente (0,93 m) queda dentro de la parcela 2c."""
import numpy as np
from shapely.geometry import Polygon
def tira(a,b,w,dentro):
    a,b=np.array(a,float),np.array(b,float); u=(b-a)/np.hypot(*(b-a)); n=np.array([-u[1],u[0]]); c=np.array([dentro.x,dentro.y])
    if (c-a)@n<0: n=-n
    return Polygon([a,b,b+n*w,a+n*w]),n*w
def post(O,U):
    if 14 in O and not O[14].get('post'):
        r=O[14]; V=r['V']; b2=[g for t,l,g,s in r['P'] if l.startswith('B2')][0]; c=b2.centroid; f=np.array(V['M'],float)*2-np.array([c.x,c.y])
        from shapely.geometry import Point
        t,d=tira(V['N'],V['M'],1.15,Point(*f)); V['D']=tuple(np.array(V['N'])+d); V['J']=tuple(np.array(V['M'])+d)
        r['P']=[(tp,l,t if l.startswith('B1') else Polygon([V[k] for k in 'OPMJDN']) if tp=='perimetro' else g,s) for tp,l,g,s in r['P']]; r['post']=True; print('1950: tira B1 del 14',round(t.area,1))
    if 27 in O and not O[27].get('post'):
        r=O[27]; V=r['V']; l1=[g for t,l,g,s in r['P'] if l.startswith('1')][0].buffer(0)
        t,d=tira(V['D'],V['A'],.93,l1.centroid); per=[g for tp,l,g,s in r['P'] if tp=='perimetro'][0].buffer(0); t=t.intersection(per)
        r['P']=[(tp,l,t if l=='Excedente' else l1.difference(t) if l.startswith('1') else g,s) for tp,l,g,s in r['P']]; r['post']=True; print('1950: excedente del 27',round(t.area,1))
def p9(O):
    """94-9: la Ruta 193 se donó con 70 m de ancho, pero en 2024 entre las Quintas 1 y 2 quedan 15 m. Se dibuja solo lo que no pisa parcelas."""
    if 9 not in O or O[9].get('post'): return
    from engine import G,unary_union
    r=O[9]; N=[]
    for t,l,g,s in r['P']:
        if l.startswith('Ruta'):
            g=g.buffer(0); g=g.difference(unary_union([z.buffer(.05) for z in G[G.intersects(g)].geometry])); g=max(getattr(g,'geoms',[g]),key=lambda a:a.area); l='Ruta 193 (70 m donados en 1941)'; print('1950: ruta del 9',round(g.area))
        N.append((t,l,g,s))
    r['P']=N; r['post']=True
_p=post
def post(O,U): p9(O); _p(O,U)
