"""Paso 2 para cualquier año: python3 cerrar.py 1946 [n ...]
Lleva los limites de cada plano ubicado (ubi.pkl) a las parcelas 2024 y mide cuanto coincide. Escribe AAAA/aj.pkl."""
import sys,os,json
y=sys.argv[1]; from ajuste import *; from ubicar import cargar
W=f'/home/user/work/{y}/'
def go(a):
    n,z,ca=a; r=ajustar(n,z['P'],z['V'],**ca)
    o=unary_union([g.buffer(.05) for t,l,g,s in r['P'] if t=='perimetro']).buffer(-.05).simplify(.05); rg=unary_union([g for t,l,g,s in z['P'] if t=='perimetro']).buffer(0)
    q=G.iloc[SI.query(o.buffer(60))]; ref=unary_union([k.boundary for k in q.geometry]); b=o.boundary
    r['cper']=b.intersection(ref.buffer(1)).length/b.length; r['cper2']=b.intersection(ref.buffer(r['tol']*1.5)).length/b.length; r['iou']=o.intersection(rg).area/o.union(rg).area
    return n,dict(r,n=n,act=r['coinc'],new=r['mov_max'],alt=None)
if __name__=='__main__':
    cargar(y); U=pickle.load(open(W+'ubi.pkl','rb')); f=W+'aj.pkl'; O=pickle.load(open(f,'rb')) if os.path.exists(f) else {}
    f2=f'/home/user/work/s/t{y}/ficha_ajuste.json'; C={int(k):v for k,v in json.load(open(f2)).items()} if os.path.exists(f2) else {}
    ns=[int(a) for a in sys.argv[2:]] or sorted(U); from multiprocessing import Pool
    with Pool() as p:
        for n,r in p.imap_unordered(go,[(n,U[n][0],C.get(n,{}).get('ajuste',{})) for n in ns if U[n]]):
            O[n]=r; a=[f"{l[:8] or t[:4]}{(g.area/s-1)*100:+.1f}" for t,l,g,s in r['P'] if s]
            print(n,'tol1.5 %.0f%% per1m %.0f%% per %.0f%% iou %.3f'%(100*r['coinc_tol'],100*r['cper'],100*r['cper2'],r['iou']),'mueve %.1f/%.1f'%(r['mov_med'],r['mov_max']),'size %.0f'%r['size'],' '.join(a)[:110],flush=True)
    if os.path.exists(f'/home/user/work/s/pasos/post{y}.py'): import importlib; importlib.import_module(f'pasos.post{y}').post(O,U)
    pickle.dump(O,open(f,'wb'))
