import sys,importlib,pickle,os,time; sys.path.insert(0,'/home/user/work/s')
from engine import *; from chk import build
def run(m,T,only=None):
    M=importlib.import_module(m); out=pickle.load(open('fits.pkl','rb')) if os.path.exists('fits.pkl') else {}
    for k,p in M.P.items():
        if only and k not in only: continue
        if k not in T: continue
        X,polys,rs=build(p); t=T[k]; kw={}
        if isinstance(t,tuple): t,kw=t
        tgt=t if hasattr(t,'area') and not hasattr(t,'geometry') else unary_union(list(t.geometry))
        main=[g for ty,l,g,s in polys if ty=='perimetro']; o=main[0]
        if len(main)>1: o=unary_union([g.buffer(12,join_style=2) for g in main]).buffer(-12,join_style=2)
        if p.get('fitwith'): o=[g for ty,l,g,s in polys if l==p['fitwith']][0]
        if o.geom_type!='Polygon': o=max(o.geoms,key=lambda g:g.area)
        r=fit(o,tgt,**kw); tf=r['tf']
        P2=[(ty,l,Polygon(tf(np.array(g.exterior.coords))),s) for ty,l,g,s in polys]
        out[k]=dict(polys=P2,verts={a:tuple(tf([x])[0]) for a,x in X.items() if not (a[0]=='r' and a[1:].isdigit())},target=tgt,q={a:r[a] for a in('tol','frac','med','rms','iou','score','alt')},rot=math.degrees(r['p'][0]),lados=rs)
        print(k,{a:(round(v,2) if isinstance(v,float) else v) for a,v in out[k]['q'].items()},'rot',round(out[k]['rot'],1),flush=True)
    pickle.dump(out,open('fits.pkl','wb')); return out
