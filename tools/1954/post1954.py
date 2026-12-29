"""Pasos propios de 1954 despues del ajuste comun (cerrar.py los corre solo)."""
import numpy as np
from shapely.geometry import Polygon
def post(B,R):
    # 38: la franja de 1 m que pasa a la parcela 4f es mas angosta que lo que el ajuste distingue: se repone con el ancho del plano,
    # del lado de adentro de la 4f, con el limite 4e/4f sobre el limite de hoy entre 4g y 4f.
    if 38 not in B: return
    r=B[38]; V={k:np.array(v,float) for k,v in r['V'].items()}; u=(V['D']-V['m'])/np.hypot(*(V['D']-V['m'])); V['k']=V['m']+u; V['i']=V['j']+u
    L={'4e':'A B o1 o2 D k m j','4f (parte)':'j m k i','4':'A B o1 o2 D k i j'}; r['P']=[(t,l,Polygon([V[z] for z in L[l].split()]) if l in L else g,s) for t,l,g,s in r['P']]; r['V']={k:tuple(map(float,v)) for k,v in V.items()}
