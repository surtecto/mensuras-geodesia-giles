"""Retoques despues del ajuste, 1958"""
import importlib; import numpy as np; from shapely.geometry import Polygon
def post(O,U):
    B=O
    def rehace(n,mod,m):
        "recintos de nuevo, con los vertices llevados a los de las parcelas 2024"
        V=B[n]['V']; V.update({k:np.array(v,float) for k,v in m.items()}); T=importlib.import_module('t1958.'+mod).P[n]['polys']
        B[n]['P']=[(t,l,Polygon([V[k][:2] for k in vs]),s) for t,l,vs,s in T]; print('post1958',n,{l:round(g.area) for t,l,g,s in B[n]['P']})
    if 13 in B:
        d=dict(A=(49740.8,829.1),B=(49832.9,937.9),t1=(49871.1,923.1),u1=(49831,816.8),t2=(49911.9,908.7),u2=(49875.5,811.2),t3=(49951.4,894),u3=(49919.9,805.7),t4=(49990.8,878.9),u4=(49963.1,800.3),t5=(50035.1,861.9),u5=(50009.1,794.7),t6=(50070.7,847.6),u6=(50047.2,789.8),t7=(50110.5,832.3),u7=(50095.9,784),t8=(50140.3,821.1),u8=(50134,779.6),C=(50196.3,802.1),u9=(50192.2,772.4),t9=(50250,788.3),u10=(50247.7,766.7),t10=(50294.5,783.1),u11=(50290.6,761.7),D=(50351.8,775.7),E=(50348.7,754.7))
        rehace(13,'c',{k:(5500000+x,6189000+y) for k,(x,y) in d.items()})
    if 18 in B: # apoyado en los bordes de la manzana y en la distancia a Ituzaingo; el ajuste comun lo torcia hacia divisiones internas
        d=dict(a=(629.6,958.7),b=(672.7,940.3),c=(670,930.8),d=(667.3,921.1),l=(626.9,949.1),k=(624.2,939.5),j=(623.5,937.3),K=(661.6,903.5),e=(663.4,907.4),f=(657.9,905.1),g=(641.45,912),h=(631.35,916.35),m=(638.65,933.3),n=(648.75,929),i=(637.75,931.2))
        rehace(18,'d',{k:(5551000+x,6188000+y) for k,(x,y) in d.items()})
    if 44 in B: # esquina tomada de la parcela 4c de 2024
        rehace(44,'g',{k:(5550000+x,6188000+y) for k,(x,y) in dict(k1=(781.0,635.5),k2=(783.5,631.1),K=(783.9,634.43)).items()})
    if 56 in B: # esquinas de las parcelas 2a y 2b de 2024
        rehace(56,'h',{k:(5550000+x,6189000+y) for k,(x,y) in dict(A=(850.8,334.2),c1=(885.4,321.1),c2=(887.4,317.5),K=(888.25,320.02)).items()})
    if 30 in B: # esquina sudoeste de la parcela 3g de 2024
        rehace(30,'g',{'E':(5550510.4,6189116.2)})
    if 60 in B: # la Mz. 1 y la Fracc. I se lotearon de nuevo: se lleva la trama del plano al contorno 2024 de cada manzana, no a los lotes actuales
        T=importlib.import_module('t1958.h').P[60]['polys']; V=B[60]['V']; R=U[60][0]['V']
        for k in ('Mz. 1,','Fracc. I,'):
            vs=sorted({v for t,l,ks,s in T if l.startswith(k) for v in ks}); X=np.array([R[v][:2] for v in vs],float); Y=np.array([V[v][:2] for v in vs],float); c=X.mean(0)
            M=np.c_[X-c,np.ones(len(X))]; w=np.ones(len(X))
            for _ in range(15):
                S=np.linalg.lstsq(M*w[:,None],Y*w[:,None],rcond=None)[0]; r=np.hypot(*(M@S-Y).T); w=1/np.sqrt(r+.1)
            Z=M@S; print('60',k,'residuo mediano',round(float(np.median(r)),2),'max',round(float(r.max()),2),'deformacion',np.round(S[:2]-np.eye(2),3).tolist())
            V.update({v:z for v,z in zip(vs,Z)})
        rehace(60,'h',{})
    def corte(a,b,c,d): # interseccion de las rectas a-b y c-d
        a,b,c,d=[np.array(q[:2],float) for q in (a,b,c,d)]; u,v=b-a,d-c; return a+u*np.linalg.solve(np.c_[u,-v],c-a)[0]
    if 2 in B: # borde sudeste de la 630a sobre el frente de la 631v de 2024, del otro lado del camino
        from engine import G
        q=G[(G.ci=='VI')&(G.pa.astype(str)=='631v')].geometry.iloc[0]; V=B[2]['V']; c=[np.array(x) for x in q.simplify(.5).exterior.coords]
        m=(np.array(V['a2'][:2],float)+np.array(V['a3'][:2],float))/2; e=min(zip(c,c[1:]),key=lambda s:np.hypot(*((s[0]+s[1])/2-m)) if np.hypot(*(s[0]-s[1]))>300 else 1e9)
        rehace(2,'a',{'a2':corte(V['a1'],V['a2'],*e),'a3':corte(V['a4'],V['a3'],*e)})
    if 40 in B: # la calle proyectada (7,50 m) quedaba aplastada: su borde interior se repone paralelo al limite este
        V=B[40]['V']; b,s=[np.array(V[k][:2],float) for k in ('B1','S1')]; u=(s-b)/np.hypot(*(s-b)); h=np.array([-u[1],u[0]]); h=h*np.sign(h@(np.array(V['M'][:2],float)-b))*7.5
        rehace(40,'g',{'N1':corte(b+h,s+h,V['M1'],V['N1']),'N':corte(b+h,s+h,V['M'],V['N']),'S':corte(b+h,s+h,V['R'],V['S'])})
