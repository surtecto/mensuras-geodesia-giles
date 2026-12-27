"""Pasos propios de 1946 despues del ajuste comun (cerrar.py los corre solo)."""
import pickle
from shapely.ops import unary_union
from shapely.geometry import Polygon
def post(B,R):
    # 41 y 90 son el mismo campo: una sola geometria. La calle nueva de tres tramos se repone con el ancho del plano,
    # porque el ajuste la habia juntado con el borde de los lotes 13 a 17.
    if 90 not in B or 41 not in B: return
    P=[p for p in B[90]['P'] if not p[1].startswith('Calle')]; L={l.split(' ')[0]:g for t,l,g,s in P if t=='lote'}; gr=lambda g:max(getattr(g,'geoms',[g]),key=lambda z:z.area)
    hu=P[0][2].difference(unary_union([g for t,l,g,s in P[1:]])).buffer(-.5,join_style=2).buffer(.5,join_style=2); den=unary_union([L[str(k)] for k in range(13,18)]+[hu]).buffer(.3,join_style=2).buffer(-.3,join_style=2)
    fu=unary_union([L[k] for k in('12','18','19','20','21')]); nor=unary_union([L[k] for k in('1','2','3','4','5','6','7','8','9','10','11')]+[g for t,l,g,s in P if t=='afectada'])
    a,b=5,30
    for _ in range(30):
        w=(a+b)/2; c=gr(fu.buffer(w,join_style=2).intersection(den).difference(fu).difference(nor)); a,b=(w,b) if c.area<27450 else (a,w)
    print('41/90: calle nueva, ancho %.1f area %.0f'%(w,c.area))
    P=[(t,l,Polygon(gr(g.difference(c)).exterior) if l.split(' ')[0] in('13','14','15','16','17') and t=='lote' else g,s) for t,l,g,s in P]; c=Polygon(c.exterior)
    otras=[Polygon(z.exterior) for z in getattr(hu,'geoms',[hu]) if z.area>3000 and z.intersection(den).area/z.area<.5 or z.area>3000 and z.distance(L['7'])<1 or z.area>3000 and z.distance(L['3'])<1]
    B[90]['P']=P; r,q=[next(g for t,l,g,s in P if l==k) for k in('Ruta 8','Bosquecillo')]
    B[41]['P']=[p for p in P if p[0]!='afectada']+[('afectada','Ruta 8 y bosque (vendidos a Vialidad Nacional)',gr(unary_union([r,q]).buffer(.05).buffer(-.05)),81401.15)]+[('afectada','Calle nueva',z,s) for z,s in [(c,27450.)]+[(z,6000.) for z in otras]]
    for k in('coinc','coinc_tol','mov_med','mov_max','cper','cper2'): B[41][k]=B[90][k]
    v={k:B[90]['V'].get(k,p) for k,p in B[41]['V'].items()}; B[41]['V']=v
