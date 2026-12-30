"""Pasos propios de 1962 despues del ajuste comun: ochavas (como 1961) y, en el 49, la esquina f sobre la linea municipal."""
from pasos.post1961 import post as ochavas
from shapely.geometry import Polygon
import numpy as np
def post(O,U):
    ochavas(O,U); r=O.get(49)
    if not r: return
    V=r['V']; m,e,g,f=[np.array(V[k]) for k in 'megf']; a=m-e; b=f-g; t=np.linalg.solve(np.array([b,-a]).T,m-g); n=g+t[0]*b
    if np.hypot(*(n-f))>2: print('49 f sin tocar',np.hypot(*(n-f))); return
    r['P']=[(k,l,Polygon([n if np.hypot(*(np.array(c)-f))<.05 else c for c in z.exterior.coords]),s) for k,l,z,s in r['P']]; V['f']=tuple(n)
    print('49 f',np.round(n-f,2),[(l,round(z.area,1),s) for k,l,z,s in r['P']])
