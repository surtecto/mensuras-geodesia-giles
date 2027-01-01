"""Pasos propios de 1957 despues del ajuste comun (cerrar.py los corre solo)."""
import numpy as np
from shapely.geometry import Polygon
def post(B,R):
    # 16: los sobrantes de las manzanas 14 (este) y 15 tienen entre 0,4 y 1,6 m de ancho y el ajuste los aplasta:
    # se dibujan con las medidas del plano, apoyados en el frente actual sobre la avenida Scully.
    if 16 in B:
        def bloque(P,Q,s0,pts):
            P,Q=np.array(P),np.array(Q); u=(Q-P)/np.linalg.norm(Q-P); n=np.array((u[1],-u[0])); n=n if n@np.array((-1,-1))>0 else -n
            return lambda ks:Polygon([P+u*(pts[k][0]-s0)+n*pts[k][1] for k in ks])
        e=bloque((5551316.7,6189362.1),(5551385.4,6189302.4),3,dict(e1=(51.35,0),e2=(64.83,0),e3=(89.54,0),e4=(90.02,1.05),e5=(64.85,1.38),e6=(51.83,1.55)))
        f=bloque((5551398.0,6189288.6),(5551457.1,6189234.2),3,dict(f1=(0,0),f2=(52.64,0),f3=(87.5,0),f4=(52.64,.38),f5=(.43,.955)))
        m={'Mz. 14, este':e(['e1','e2','e3','e4','e5','e6']),'Mz. 14, 16':e(['e1','e2','e5','e6']),'Mz. 14, 17':e(['e2','e3','e4','e5']),'Mz. 15':f(['f1','f2','f3','f4','f5']),'Mz. 15, 3':f(['f1','f2','f4','f5']),'Mz. 15, 4':f(['f2','f3','f4'])}
        B[16]['P']=[(t,l,m.get(l,g),s) for t,l,g,s in B[16]['P']]
        print('post1957 16:',{k:round(g.area,1) for k,g in m.items()})
    def corre(n,m):
        """mueve vertices ya ajustados: m = {vertice: (x,y)}, en todas las partes que lo usan"""
        r=B[n]; k={tuple(np.round(r['V'][v],2)):p for v,p in m.items()}
        r['P']=[(t,l,Polygon([k.get(tuple(np.round(c[:2],2)),c[:2]) for c in g.exterior.coords]),s) for t,l,g,s in r['P']]
        for v,p in m.items(): r['V'][v]=np.array(p)
        print('post1957',n,{l:round(g.area) for t,l,g,s in r['P']})
    # 21: el lote 294m incluye una franja de unos 11,8 m junto al lindero noroeste, que el ajuste aplastaba
    if 21 in B:
        V={k:np.array(v,float) for k,v in B[21]['V'].items()}; a,b=V['p46'],V['o9']; u=(b-a)/np.linalg.norm(b-a); n=np.array((u[1],-u[0])); n=n if n@(V['p80']-a)>0 else -n
        w={'p75':11.8,'p76':11.75,'p77':11.7,'p78':11.65,'p79':11.6}
        V.update({k:a+u*((V[k]-a)@u)+n*d for k,d in w.items()}); B[21]['V'].update({k:V[k] for k in w})
        L={'294k':'p75 p76 p82 p83 p85 p86','294j':'p76 p77 p81 p82','294i':'p77 p78 p80 p81','294h':'p78 p79 s10 o10 p80','Franja de la Ruta 8':'o9 p9 p10 o10 s10 p79'}
        g={l:Polygon([V[k] for k in q.split()]) for l,q in L.items()}; P=B[21]['P']; per=next(x[2] for x in P if x[0]=='perimetro')
        m=per
        for x in [*g.values(),next(x[2] for x in P if x[1]=='294n')]: m=m.difference(x.buffer(.01,join_style=2))
        g['294m']=max(getattr(m,'geoms',[m]),key=lambda z:z.area)
        B[21]['P']=[(t,l,g.get(l,z),s) for t,l,z,s in P]; print('post1957 21',{l:round(z.area) for l,z in g.items()})
    # 3: esquina sudeste y quiebre del fondo, sobre los vertices de la parcela 1c actual
    if 3 in B: corre(3,{'f':(5550889.4,6188865.8),'e':(5550891.0,6188871.7),'d':(5550889.6,6188872.2)})
    # 38, 41 y 45: lotes que existen hoy con el mismo nombre; se llevan sus vertices a los de la parcela 2024
    def cruce(a,b,c,d):
        a,b,c,d=map(np.array,(a,b,c,d)); t=np.linalg.solve(np.c_[b-a,c-d],c-a)[0]; return tuple(a+t*(b-a))
    def rehace(n,mod,m):
        """recintos de nuevo a partir de los vertices, sin los puntos intermedios que agrega el ajuste"""
        import importlib
        V=B[n]['V']; V.update({k:np.array(v,float) for k,v in m.items()}); T=importlib.import_module('t1957.'+mod).P[n]['polys']
        B[n]['P']=[(t,l,Polygon([V[k][:2] for k in vs]),s) for t,l,vs,s in T]; print('post1957',n,{l:round(g.area) for t,l,g,s in B[n]['P']})
    y0,x0=6188000,5551000; q=lambda x,y:(x0+x,y0+y)
    if 38 in B:
        m=dict(a=q(333.4,887),b=q(344.5,927.9),x=q(346.7,927.1),n=q(341.6,907.3),u=q(338,894.8),y=q(335.5,886.2),q=q(363.2,920.8),o=q(364.7,917.3),m=q(360.8,903.2),v=q(357.2,890.7),d=q(353.9,878.9)); m['K']=cruce(m['x'],m['q'],m['m'],m['o']); rehace(38,'e',m)
    if 41 in B:
        m=dict(o=q(271.3,542.1),q=q(267.2,539.9),d=q(261.6,522.8),b=q(308,529.4),c=q(301.1,508.3),u=q(298.8,532.7),v=q(291.6,511.6)); m['K']=cruce(m['u'],m['o'],m['d'],m['q']); m['n']=tuple(np.array(m['o'])+(np.array(m['u'])-np.array(m['o']))*18.7/28.7); w=np.array(B[41]['V']['m']); r0,r1=np.array(m['d']),np.array(m['c']); m['m']=tuple(r0+(r1-r0)*22.26/42.2); rehace(41,'f',m)
    if 45 in B:
        m=dict(a=q(8.4,805.6),d=q(29.8,797.7),n=q(10.9,815.4),k=q(32.6,807.6),u=q(13.3,825.2),m=q(35.3,817.1),v=q(23,821.6),b=q(21.3,846.8),w=q(30.7,843.1),q=q(38.7,839.9),o=q(40.6,835.4)); m['K']=cruce(m['b'],m['q'],m['m'],m['o']); rehace(45,'g',m)
    # 46: la calle cedida se apoya en el borde sudeste de la parcela 342a actual, con sus 16 m
    if 46 in B:
        d,a=np.array((5568891.5,6191174.2)),np.array((5568549.3,6190960.)); V=B[46]['V']; uE=np.array(V['E'])-d; uE/=np.linalg.norm(uE); uF=np.array(V['F'])-a; uF/=np.linalg.norm(uF)
        corre(46,dict(d=tuple(d),a=tuple(a),e=tuple(d+16.01*uE),f=tuple(a+16.01*uF)))
