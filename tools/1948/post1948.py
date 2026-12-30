"""Paso propio de 1948. 94-81: el plano separa las Quintas 1 y 2 con la Ruta 193 de 70 m; en las parcelas 2024 quedan 15 m.
La Quinta 2 se lleva a sus parcelas (Circ. I Secc. E Qta. 2, 1 a 31), que coinciden con la nueva división del 94-9-1950."""
import json,os
from shapely.geometry import Polygon
def post(O,U):
    if 81 not in O or O[81].get('post'): return
    from engine import unary_union
    f=[p for p in('/home/user/work/s/t1948/quinta2.json',os.path.join(os.path.dirname(__file__),'quinta2.json')) if os.path.exists(p)][0]; Q={k:Polygon(v) for k,v in json.load(open(f)).items()}; r=O[81]; N=[]
    for t,l,g,s in r['P']:
        if l.startswith('Quinta 2-'): g=Q[l.split('-')[1]]
        elif l.startswith('Ruta 193'): g=Q['ruta']
        N.append((t,l,g,s))
    u=unary_union([g.buffer(.6,join_style=2) for t,l,g,s in N if t!='perimetro']).buffer(-.6,join_style=2); u=max(getattr(u,'geoms',[u]),key=lambda a:a.area)
    r['P']=[(t,l,Polygon(u.exterior) if t=='perimetro' else g,s) for t,l,g,s in N]; r['post']=True; print('1948: Quinta 2 del 81 en sus parcelas; contorno',round(u.area))
